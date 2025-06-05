<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <div
            v-if="isInitializing"
            class="d-flex justify-center align-center flex-column text-center my-16"
          >
            <v-progress-circular
              color="primary"
              indeterminate
            ></v-progress-circular>
            <span class="text-h5 mt-4">
              {{ $t(sharedMessages.verifyingAccount) }}
            </span>
          </div>
          <div class="d-flex justify-center">
            <v-alert v-if="codeResent" type="success" class="error-alert">
              {{ $t(sharedMessages.codeResent) }}
            </v-alert>
            <v-alert v-if="errorAlert" type="error" class="mb-8">
              {{ errorAlert }}
            </v-alert>
          </div>
          <BaseFormCard
            v-if="!isInitializing"
            :header="$t(sharedMessages.twoFactorAuthentication)"
          >
            <template #content>
              <v-card-text>
                <VerifyForm
                  :verification-token="verificationToken"
                  :phone-number="tfaPhoneNumber"
                  :disabled="resendRequired"
                  :mode="mode"
                  :is-valid-form.sync="isValidForm"
                  @update:verificationToken="updateVerificationToken"
                  @update:isValidForm="isValidForm = $event"
                  @submit="verifyCode"
                />
              </v-card-text>
            </template>
            <template #action>
              <v-card-actions>
                <BaseButtonSubmit
                  class="px-2"
                  :text="$t(m.verify)"
                  :disabled="!isValidForm || resendRequired || isVerifying"
                  :is-loading="isVerifying"
                  data-cy="login-button"
                  @click="verifyCode"
                />
              </v-card-actions>
              <v-card-actions v-if="mode === 'phone_code'">
                <BaseButtonText
                  class="mt-2"
                  :color="waitForCooldown ? 'grey' : 'primary'"
                  :text="
                    waitForCooldown
                      ? $t(sharedMessages.resendWait, {
                          seconds: cooldownTimeLeft,
                        })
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
                  @click="() => switchMode('phone_code')"
                >
                  {{ $t(sharedMessages.useSmsCode) }}
                </v-btn>
                <v-btn
                  v-if="mode === 'phone_code'"
                  text
                  small
                  color="primary"
                  width="100%"
                  @click="() => switchMode('totp')"
                >
                  {{ $t(sharedMessages.useTotp) }}
                </v-btn>
              </v-card-actions>
              <p
                v-if="canUseBackupCodes && mode !== 'backup_code'"
                class="text-center small mb-2"
              >
                {{ $t(sharedMessages.lostAccessToDevice) }}
                <button
                  class="link-like"
                  @click="() => switchMode('backup_code')"
                >
                  {{ $t(sharedMessages.useBackupCode) }}
                </button>
              </p>
              <p v-if="mode === 'backup_code'" class="text-center small mb-2">
                <button class="link-like" @click="() => switchMode('default')">
                  {{ $t(sharedMessages.goBackToNormalTfa) }}
                </button>
              </p>
            </template>
          </BaseFormCard>
          <div
            v-if="!isInitializing"
            class="text-center my-4 mx-4 text-subtitle-2 text-grey"
          >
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
import { ref, onMounted } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import BaseButtonText from '@/views/base/BaseButtonText.vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import VerifyForm from '@/views/pages/login/VerifyForm.vue';
import { useVerification } from '@/composables/useVerification';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  verify: '認証',
  needSupport: 'サポートが必要ですか？',
  contactSupportSms:
    'アカウントの確認がうまくいかない場合や、SMSコードが届かない場合は、',
  contactSupportPlain: 'アカウントにサインインできない場合は、',
  supportLink: 'サポートに連絡してください。',
});

const isValidForm = ref<boolean>(false);

// Use the verification composable
const {
  mode,
  verificationToken,
  isInitializing,
  isVerifying,
  errorAlert,
  waitForCooldown,
  resendingCode,
  resendRequired,
  codeResent,
  cooldownTimeLeft,
  tfaPhoneNumber,
  showAlternatives,
  canUseBackupCodes,
  verifyCode,
  resendCode,
  updateVerificationToken,
  initializeVerification,
  switchMode,
} = useVerification({
  isDialog: false,
});

// Initialize on mount
onMounted(async () => {
  await initializeVerification();
});
</script>
<style lang="scss" scoped>
button.link-like {
  color: #3d7a64;
  text-decoration: underline;
  cursor: pointer;
  background: none;
  border: none;
  padding: 0;
}
</style>
