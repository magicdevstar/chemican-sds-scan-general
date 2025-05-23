<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <div
            v-if="verificationPending"
            class="d-flex justify-center align-center flex-column text-center my-16"
          >
            <v-progress-circular
              color="primary"
              indeterminate
            ></v-progress-circular>
            <span class="text-h5 mt-4">
              {{ $t(m.verifyingAccount) }}
            </span>
          </div>
          <div class="d-flex justify-center">
            <v-alert v-if="codeResent" type="success" class="error-alert">
              {{ $t(m.codeResent) }}
            </v-alert>
            <v-alert v-if="errorAlert" type="error" class="mb-8">
              {{ errorAlert }}
            </v-alert>
          </div>
          <BaseFormCard
            v-if="!verificationPending"
            :header="$t(sharedMessages.twoFactorAuthentication)"
          >
            <template #content>
              <v-card-text>
                <VerifyForm
                  :totp="totp"
                  :phone-number="tfaPhoneNumber"
                  :disabled="resendRequired"
                  :mode="props.mode"
                  @update:totp="totp = $event"
                  @update:isValidForm="isValidForm = $event"
                  @submit="verifyTotp"
                />
              </v-card-text>
            </template>
            <template #action>
              <v-card-actions>
                <BaseButtonSubmit
                  class="px-2"
                  :text="$t(m.verify)"
                  :disabled="!isValidForm || resendRequired"
                  :is-loading="isLoading"
                  data-cy="login-button"
                  @click="verifyTotp"
                />
              </v-card-actions>
              <v-card-actions v-if="mode === 'phone_code'">
                <BaseButtonText
                  class="mt-2"
                  :color="waitForCooldown ? 'grey' : 'primary'"
                  :text="
                    waitForCooldown
                      ? $t(m.resendWait, { seconds: cooldownTimeLeft })
                      : $t(sharedMessages.resendCode)
                  "
                  :is-loading="resendingCode"
                  :disabled="waitForCooldown"
                  @click="resendCode"
                />
              </v-card-actions>
              <v-card-actions v-if="showAlternatives">
                <v-btn
                  v-if="mode === 'totp'"
                  color="primary"
                  text
                  small
                  width="100%"
                  @click="
                    () =>
                      router.push({
                        name: 'loginVerify',
                        params: { mode: 'phone_code' },
                      })
                  "
                >
                  {{ $t(m.useSmsCode) }}
                </v-btn>
                <v-btn
                  v-if="mode === 'phone_code'"
                  text
                  small
                  color="primary"
                  width="100%"
                  @click="
                    () =>
                      router.push({
                        name: 'loginVerify',
                        params: { mode: 'totp' },
                      })
                  "
                >
                  {{ $t(sharedMessages.useTotp) }}
                </v-btn>
              </v-card-actions>
              <p
                v-if="canUseBackupCodes && mode !== 'backup_code'"
                class="text-center small mb-2"
              >
                {{ $t(m.lostAccessToDevice) }}
                <a href="/#/login/verify/backup_code">
                  {{ $t(m.useBackupCode) }}
                </a>
              </p>
              <p v-if="mode === 'backup_code'" class="text-center small mb-2">
                <a href="#" @click="() => router.go(-1)">
                  {{ $t(m.goBackToNormalTfa) }}
                </a>
              </p>
            </template>
          </BaseFormCard>
          <div class="text-center my-4 mx-4 text-subtitle-2 text-grey">
            <strong>{{ $t(m.needSupport) }}</strong
            ><br />
            {{
              $t(
                mode === 'phone_code'
                  ? m.contactSupportSms
                  : m.contactSupportPlain
              )
            }}
            <a
              href="https://chemican.com/contact"
              target="_blank"
              rel="noopener noreferrer"
            >
              {{ $t(m.supportLink) }}
            </a>
          </div>
        </v-flex>
      </v-layout>
    </v-container>
  </v-main>
</template>

<script setup lang="ts">
import { ref, defineProps, watch } from 'vue';
import clerk, { getMessageKeyByClerkError } from '@/lib/clerk';
import router from '@/router';
import { SignInResource } from '@/lib/clerk';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import BaseButtonText from '@/views/base/BaseButtonText.vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import VerifyForm from '@/views/pages/login/VerifyForm.vue';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  resendCooldown: '再送信は30秒後に可能です。',
  verifyingAccount: 'アカウントを確認しますので、しばらくお待ちください。',
  codeResent: 'コードが再送信されました。',
  verify: '認証',
  resendWait: '再送信まで {seconds} 秒',
  needSupport: 'サポートが必要ですか？',
  contactSupportSms:
    'アカウントの確認がうまくいかない場合や、SMSコードが届かない場合は、',
  contactSupportPlain: 'アカウントにサインインできない場合は、',
  supportLink: 'サポートに連絡してください。',
  useSmsCode: 'SMSコードを使う',
  lostAccessToDevice: 'デバイスへのアクセスを失いましたか？',
  useBackupCode: 'バックアップコードを使う',
  goBackToNormalTfa: '通常の二要素認証に戻る',
});

const props = defineProps<{
  mode: 'phone_code' | 'totp' | 'backup_code';
}>();

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const verificationPending = ref(false);
const totp = ref('');
const errorAlert = ref('');
const waitForCooldown = ref(false);
const resendingCode = ref(false);
const resendRequired = ref(false);
const codeResent = ref(false);
const cooldownInterval = ref<number | null>(null);
const cooldownTimeLeft = ref(RESEND_DELAY / 1000);
const signInAttempt = ref<SignInResource>(null);
const showAlternatives = ref(false);
const canUseBackupCodes = ref(false);
const tfaPhoneNumber = ref('');
const initialRender = ref(true);

let resendCooldown = false;
const RESEND_DELAY = 30000;

const verifyTotp = async () => {
  isLoading.value = true;
  codeResent.value = false;
  try {
    const signIn = await clerk.client.signIn.attemptSecondFactor({
      strategy: props.mode,
      code: totp.value,
    });
    signInAttempt.value = signIn;
    if (signIn.status === 'complete') {
      await clerk.setActive({ session: signIn.createdSessionId });
      window.location.reload();
    } else {
      throw new Error('Unknown error');
    }
  } catch (error) {
    errorAlert.value = getMessageKeyByClerkError(error);
  } finally {
    isLoading.value = false;
  }
};

const resendCode = async () => {
  if (resendCooldown) {
    alert($t(m.resendCooldown));
    return;
  }
  if (!clerk.client.signIn) {
    return;
  }

  totp.value = '';
  errorAlert.value = '';
  resendingCode.value = true;
  codeResent.value = false;

  startResendCooldown();

  try {
    const phoneNumberFactor = clerk.client.signIn.supportedSecondFactors.find(
      (sf) => sf.strategy === 'phone_code'
    );
    tfaPhoneNumber.value = phoneNumberFactor.safeIdentifier;

    // Resend the SMS by starting the second factor process again
    await clerk.client.signIn.prepareSecondFactor({
      strategy: 'phone_code',
      phoneNumberId: phoneNumberFactor.phoneNumberId,
    });
    codeResent.value = true;
  } catch (error) {
    errorAlert.value = getMessageKeyByClerkError(error);
  } finally {
    resendingCode.value = false;
    resendRequired.value = false;
  }
  codeResent.value = true;
};

const startResendCooldown = () => {
  waitForCooldown.value = true;

  cooldownTimeLeft.value = RESEND_DELAY / 1000;
  cooldownInterval.value = setInterval(() => {
    cooldownTimeLeft.value -= 1;
    if (cooldownTimeLeft.value <= 0) {
      waitForCooldown.value = false;
      clearInterval(cooldownInterval.value);
      cooldownInterval.value = null;
    }
  }, 1000);
};

watch(
  () => props.mode,
  async (mode) => {
    totp.value = '';
    isValidForm.value = false;
    errorAlert.value = '';
    resendRequired.value = false;
    codeResent.value = false;

    const signIn = clerk.client.signIn;
    const firstFactorCompleteAt = clerk.client.updatedAt;
    const secondFactorExpireAt = firstFactorCompleteAt
      ? new Date(firstFactorCompleteAt.getTime() + 10 * 60 * 1000)
      : null; // Clerk's TFA timeout is 10 minutes
    if (
      !signIn ||
      signIn.status !== 'needs_second_factor' ||
      !signIn.supportedSecondFactors ||
      !signIn.supportedSecondFactors.length ||
      secondFactorExpireAt < new Date()
    ) {
      router.push({ name: 'login' });
      return;
    }

    if (!signIn.supportedSecondFactors?.find((sf) => sf.strategy === mode)) {
      router.push({
        name: 'loginVerify',
        params: { mode: signIn.supportedSecondFactors[0].strategy },
      });
      return;
    }

    const availableMethods = signIn.supportedSecondFactors.map(
      (sf) => sf.strategy
    );
    showAlternatives.value =
      availableMethods.filter((m) => m !== 'backup_code').length > 1;

    // Backup codes are automatically generated also when setting up phone code TFA,
    // However, we haven't added the required UI yet, so we will only show it when totp is enabled.
    // TODO: Add UI for backup codes during phone code setup
    canUseBackupCodes.value =
      availableMethods.includes('totp') &&
      availableMethods.includes('backup_code');

    // Prepare the second factor if necessary
    if (mode === 'phone_code') {
      const phoneNumberFactor = signIn.supportedSecondFactors.find(
        (sf) => sf.strategy === 'phone_code'
      );
      tfaPhoneNumber.value = phoneNumberFactor.safeIdentifier;

      // Ensure the code only gets sent when switching and not initially.
      // The preparation is done in the login action, this is to prevent
      // code spamming when refreshing.
      if (!initialRender.value) {
        await signIn.prepareSecondFactor({
          strategy: mode,
          phoneNumberId: phoneNumberFactor.phoneNumberId,
        });
      }
    }
    initialRender.value = false;
  },
  { immediate: true }
);
</script>
