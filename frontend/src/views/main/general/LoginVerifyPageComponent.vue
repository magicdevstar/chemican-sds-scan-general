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
                  :phone-number="props.tfaPhoneNumber"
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
              <v-card-actions>
                <BaseButtonText
                  v-if="mode === 'phone_code'"
                  class="mt-2"
                  color="primary"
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
              <div class="text-center my-4 mx-4 text-subtitle-2 text-grey">
                <strong>{{ $t(m.needSupport) }}</strong
                ><br />
                {{ $t(m.contactSupport) }}
                <a
                  href="https://chemican.com/contact"
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  {{ $t(m.supportLink) }}
                </a>
              </div>
            </template>
          </BaseFormCard>
        </v-flex>
      </v-layout>
    </v-container>
  </v-main>
</template>

<script setup lang="ts">
import { ref, defineProps, onMounted } from 'vue';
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
  contactSupport:
    'アカウントの確認がうまくいかない場合や、SMSコードが届かない場合は、',
  supportLink: 'サポートに連絡してください。',
});

const props = defineProps<{
  tfaPhoneNumber?: string;
  mode: 'phone_code' | 'totp';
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
    // Resend the SMS by starting the second factor process again
    await clerk.client.signIn.prepareSecondFactor({
      strategy: props.mode,
      phoneNumberId:
        clerk.client.signIn.supportedSecondFactors?.[0]?.phoneNumberId,
    });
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

onMounted(() => {
  console.log(clerk.client.signIn);
  if (
    !clerk.client.signIn ||
    clerk.client.signIn.status !== 'needs_second_factor'
  ) {
    router.push({ name: 'login' });
  }
});
</script>
