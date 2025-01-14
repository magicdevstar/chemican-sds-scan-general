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
            :header="$t(m.twoFactorAuth)"
          >
            <template #content>
              <v-card-text>
                <VerifyForm
                  :totp="totp"
                  :phone-number="props.tfaPhoneNumber"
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
                  :disabled="!isValidForm"
                  :is-loading="isLoading"
                  data-cy="login-button"
                  @click="verifyTotp"
                />
              </v-card-actions>
              <v-card-actions>
                <BaseButtonText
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
                  href="https://support.chemican.com/hc/ja/requests/new"
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  {{ $t(m.supportLink) }}
                </a>
              </div>
            </template>
          </BaseFormCard>
          <div id="recaptcha-container"><div id="recaptcha-element"></div></div>
        </v-flex>
      </v-layout>
    </v-container>
  </v-main>
</template>

<script setup lang="ts">
import { store } from '@/store/index';
import { ref, onMounted, defineProps, onBeforeUnmount } from 'vue';
import { auth } from '@/lib/firebase';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import {
  dispatchVerify2Fa,
  dispatchRouteLogOut,
} from '@/store/main/actionsMain';
import { RecaptchaVerifier, signInWithPhoneNumber } from '@firebase/auth';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import BaseButtonText from '@/views/base/BaseButtonText.vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import VerifyForm from '@/views/pages/login/VerifyForm.vue';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  invalidCode: '無効なコードです。もう一度お試しください。',
  expiredCode:
    'コードの有効期限が切れました（コードは15分間有効です）。もう一度お試しください。',
  invalidPhoneNumber: '無効な電話番号です。もう一度お試しください。',
  resendCooldown: '再送信は30秒後に可能です。',
  verifyingAccount: 'アカウントを確認しますので、しばらくお待ちください。',
  codeResent: 'コードが再送信されました。',
  twoFactorAuth: '二要素認証',
  verify: '認証',
  resendWait: '再送信まで {seconds} 秒',
  needSupport: 'サポートが必要ですか？',
  contactSupport:
    'アカウントの確認がうまくいかない場合や、SMSコードが届かない場合は、',
  supportLink: 'サポートに連絡してください。',
  tooManyRequests:
    'ログイン試行の回数が上限に達しました。現在、SMS認証コードは一時的に送信できません。しばらく待ってから再試行してください。',
});

const props = defineProps<{
  tfaPhoneNumber: string;
  tfaToken: string;
}>();

// Redirect to login if essential props are missing
if (!props.tfaPhoneNumber || !props.tfaToken) {
  dispatchRouteLogOut(store);
}

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const verificationPending = ref(false);
const totp = ref('');
const codeSent = ref(false);
const errorAlert = ref('');
const waitForCooldown = ref(false);
const resendingCode = ref(false);
const codeResent = ref(false);
const cooldownInterval = ref<number | null>(null);
const cooldownTimeLeft = ref(RESEND_DELAY / 1000);

let resendCooldown = false;
const RESEND_DELAY = 30000;

const setupRecaptcha = () => {
  window.recaptchaVerifier?.clear();
  document.getElementById('recaptcha-container').innerHTML =
    '<div id="recaptcha-element"></div>';
  window.recaptchaVerifier = new RecaptchaVerifier(auth, 'recaptcha-element', {
    size: 'invisible',
  });
};

const verifyTotp = () => {
  isLoading.value = true;
  codeResent.value = false;
  window.confirmationResult
    .confirm(totp.value)
    .then((result) => {
      const idToken = result._tokenResponse.idToken;
      const tfaToken = props.tfaToken;
      dispatchVerify2Fa(store, { idToken, tfaToken });
    })
    .catch((error) => {
      if (error.code === 'auth/invalid-verification-code') {
        errorAlert.value = $t(m.invalidCode);
      } else if (error.code === 'auth/code-expired') {
        errorAlert.value = $t(m.expiredCode);
      } else {
        errorAlert.value = $t(sharedMessages.genericError);
      }
    })
    .finally(() => {
      isLoading.value = false;
    });
};

const startPhoneVerification = (phoneNumber: string) => {
  errorAlert.value = '';
  verificationPending.value = true;
  setupRecaptcha();
  const appVerifier = window.recaptchaVerifier;

  signInWithPhoneNumber(auth, phoneNumber, appVerifier)
    .then((confirmationResult) => {
      window.confirmationResult = confirmationResult;
      codeSent.value = true;
      verificationPending.value = false;
    })
    .catch((error) => {
      if (error.code === 'auth/invalid-phone-number') {
        errorAlert.value = $t(m.invalidPhoneNumber);
      } else if (error.code === 'auth/too-many-requests') {
        errorAlert.value = $t(m.tooManyRequests);
      } else {
        errorAlert.value = $t(sharedMessages.genericError);
      }
      dispatchRouteLogOut(store, {
        messageText: errorAlert.value,
        messageType: 'error',
      });
    });
};

const resendCode = () => {
  if (resendCooldown) {
    alert($t(m.resendCooldown));
    return;
  }
  totp.value = '';
  errorAlert.value = '';
  resendingCode.value = true;
  codeResent.value = false;

  setupRecaptcha();
  const appVerifier = window.recaptchaVerifier;

  signInWithPhoneNumber(auth, props.tfaPhoneNumber, appVerifier)
    .then((confirmationResult) => {
      window.confirmationResult = confirmationResult;
      codeResent.value = true;
      startResendCooldown();
    })
    .catch((error) => {
      if (error.code === 'auth/invalid-verification-code') {
        errorAlert.value = $t(m.invalidCode);
      } else {
        errorAlert.value = $t(sharedMessages.genericError);
      }
    })
    .finally(() => {
      resendingCode.value = false;
    });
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
  startPhoneVerification(props.tfaPhoneNumber);
});

onBeforeUnmount(() => {
  if (window.recaptchaVerifier) {
    window.recaptchaVerifier.clear();
    window.recaptchaVerifier = null;
    if (document.getElementById('recaptcha-container')) {
      document.getElementById('recaptcha-container').innerHTML = '';
    }
  }
});
</script>
