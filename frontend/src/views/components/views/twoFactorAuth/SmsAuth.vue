<template>
  <v-col class="phone-auth-board">
    <v-row v-if="!codeSent" class="phone-number-input">
      <label for="phone" class="label">{{
        $t(sharedMessages.phoneNumber)
      }}</label>
      <div class="phone-input-group">
        <v-select
          v-model="selectedCountry"
          :items="countryCodes"
          class="country-code-dropdown"
          :label="$t(m.countryCode)"
          hide-details
          item-value="code"
          item-text="name"
          return-object
        >
          <template #selection="{ item }">
            <span v-if="item">
              <span class="selection-flag-emoji">
                {{ getFlagEmoji(item.code) }}
              </span>
              {{ item.dial_code }}
            </span>
            <span v-else>{{ $t(m.selectCountry) }}</span>
          </template>
          <!-- Item Slot -->
          <template #item="{ item, attrs, on }">
            <v-list-item v-bind="attrs" v-on="on">
              <v-list-item-content>
                <v-list-item-title>
                  <v-row no-gutters class="align-center">
                    <span class="item-flag-emoji">
                      {{ getFlagEmoji(item.code) }}
                    </span>
                    <span> {{ item.name }} ({{ item.dial_code }}) </span>
                  </v-row>
                </v-list-item-title>
              </v-list-item-content>
            </v-list-item>
          </template>
        </v-select>
        <v-text-field
          id="phone"
          v-model="phoneNumber"
          class="phone"
          :placeholder="$t(sharedMessages.contactPhoneNumber)"
          autofocus
          hide-details="auto"
          :error="phoneNumberError"
          :error-messages="phoneNumberError && $t(m.invalidPhoneNumber)"
          @keypress="handleKeypressPhone"
        ></v-text-field>
      </div>
      <p class="disclaimer">{{ $t(m.disclaimer) }}</p>
      <v-btn
        color="primary"
        :loading="sendingCode"
        :disabled="!phoneNumber"
        @click="handlePhoneNumberSubmit"
      >
        {{ $t(m.sendCode) }}
      </v-btn>
    </v-row>
    <v-row v-if="sendingCode">
      <v-progress-linear indeterminate color="primary"></v-progress-linear>
    </v-row>
    <v-row v-if="codeSent" class="otp-input">
      <div class="mb-4">{{ $t(m.codeSentInfo) }}</div>
      <div class="otp-container">
        <v-otp-input
          ref="otpInput"
          v-model="otp"
          type="number"
          inputmode="numeric"
          length="6"
          plain
          @input="submitIfComplete"
          @keydown="handleKeydownOtp"
        ></v-otp-input>
      </div>
      <div class="button-container">
        <v-btn
          color="primary"
          :disabled="otp.length < 6 || resendingCode"
          :loading="verificationPending"
          @click="verifyCode"
        >
          <span>{{ $t(sharedMessages.enableSmsAuth) }}</span>
        </v-btn>
        <v-btn
          id="resendButton"
          variant="text"
          :loading="resendingCode"
          :disabled="waitForCooldown"
          @click="resendCode()"
        >
          <span v-if="waitForCooldown">
            {{ $t(sharedMessages.resendCode) }} {{ cooldownTimeLeft
            }}{{ $t(m.seconds) }}
          </span>
          <span v-else>{{ $t(sharedMessages.resendCode) }}</span>
        </v-btn>
      </div>
      <a
        href="#"
        class="change-number"
        @click="
          codeSent = false;
          errorAlert = '';
          codeResent = false;
        "
      >
        {{ $t(m.changePhoneNumber) }}
      </a>
    </v-row>
    <v-row v-if="codeResent">
      <v-alert type="success" class="error-alert">{{
        $t(m.codeResentSuccess)
      }}</v-alert>
    </v-row>
    <v-row v-if="errorAlert">
      <v-alert type="error" class="error-alert">{{ errorAlert }}</v-alert>
    </v-row>
    <LogoutConfirmDialog
      :is-open="isOpenDialog"
      :title-text="$t(m.logoutTitle)"
      @openDialog="handleLogoutConfirmation"
    />
  </v-col>
</template>

<script setup lang="ts">
import { ref, onBeforeUnmount } from 'vue';
import clerk, { getMessageKeyByClerkError } from '@/lib/clerk';
import { dispatchLogOut } from '@/store/main/actionsMain';
import { store } from '@/store/index';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import LogoutConfirmDialog from './LogoutConfirmDialog.vue';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  countryCode: '国コード',
  selectCountry: '国を選択してください',
  invalidPhoneNumber:
    '無効な電話番号です。10から15桁の数字を入力してください。',
  disclaimer: '税金やデータ料金が適用される場合があります',
  sendCode: 'コードを送信',
  codeSentInfo:
    'お客様のアカウントに関連付けられている電話番号に送信した認証コードを入力してください。(認証コードは15分間有効です)',
  changePhoneNumber: '電話番号を変更',
  codeResentSuccess: 'コードが再送信されました',
  logoutTitle: 'ログアウト中です',
  smsEnabledMessage: '2要素認証が有効化されました。再度ログインしてください。',
  invalidCode: '無効なコードです。もう一度お試しください',
  expiredCode:
    'コードの有効期限が切れました（コードは15分間有効です）。もう一度お試しください',
  genericError: 'エラーが発生しました。もう一度お試しください',
  tooManyRequests: 'リクエストが多すぎます。しばらくしてから再試行してください',
  resendCooldownMessage: '再送信は30秒後に可能です',
  seconds: '秒',
});

const getFlagEmoji = (countryCode) => {
  return countryCode
    .toUpperCase()
    .replace(/./g, (char) => String.fromCodePoint(127397 + char.charCodeAt()));
};

const selectedCountry = ref({
  name: 'Japan',
  code: 'JP',
  dial_code: '+81',
});
const phoneNumber = ref('');
const fullPhoneNumber = ref('');
const otp = ref('');
const phoneNumberError = ref(false);
const sendingCode = ref(false);
const verificationPending = ref(false);
const codeSent = ref(false);
const waitForCooldown = ref(false);
const codeResent = ref(false);
const cooldownInterval = ref<number | null>(null);
const cooldownTimeLeft = ref(RESEND_DELAY / 1000);
const resendingCode = ref(false);
const isOpenDialog = ref(false);
const errorAlert = ref('');
const otpInput = ref(null);
const phoneObj = ref(null);

let resendCooldown = false; // Variable to manage cooldown state
const RESEND_DELAY = 30000; // 30 seconds cooldown (adjust as needed)

// List of countries with their respective codes
const countryCodes = ref([
  { name: 'Japan', code: 'JP', dial_code: '+81' },
  { name: 'United States', code: 'US', dial_code: '+1' },
  { name: 'United Kingdom', code: 'GB', dial_code: '+44' },
  { name: 'India', code: 'IN', dial_code: '+91' },
  { name: 'Australia', code: 'AU', dial_code: '+61' },
  { name: 'Canada', code: 'CA', dial_code: '+1' },
  { name: 'China', code: 'CN', dial_code: '+86' },
  { name: 'Germany', code: 'DE', dial_code: '+49' },
  { name: 'France', code: 'FR', dial_code: '+33' },
  { name: 'Brazil', code: 'BR', dial_code: '+55' },
  { name: 'South Africa', code: 'ZA', dial_code: '+27' },
  { name: 'Russia', code: 'RU', dial_code: '+7' },
  { name: 'Mexico', code: 'MX', dial_code: '+52' },
  { name: 'Italy', code: 'IT', dial_code: '+39' },
  { name: 'Spain', code: 'ES', dial_code: '+34' },
  { name: 'Sweden', code: 'SE', dial_code: '+46' },
  { name: 'Netherlands', code: 'NL', dial_code: '+31' },
  { name: 'New Zealand', code: 'NZ', dial_code: '+64' },
  { name: 'Switzerland', code: 'CH', dial_code: '+41' },
  { name: 'Turkey', code: 'TR', dial_code: '+90' },
  { name: 'Singapore', code: 'SG', dial_code: '+65' },
  { name: 'Saudi Arabia', code: 'SA', dial_code: '+966' },
  { name: 'Argentina', code: 'AR', dial_code: '+54' },
  { name: 'Malaysia', code: 'MY', dial_code: '+60' },
  { name: 'Thailand', code: 'TH', dial_code: '+66' },
]);

const startPhoneVerification = async (phoneNumber) => {
  errorAlert.value = '';
  sendingCode.value = true;

  try {
    const res = await clerk.user.createPhoneNumber({ phoneNumber });
    phoneObj.value = clerk.user.phoneNumbers.find((a) => a.id === res.id);
    phoneObj.value.prepareVerification();
    codeSent.value = true;
    sendingCode.value = false;
    setTimeout(() => {
      otpInput?.value?.focus();
    });
  } catch (error) {
    console.log(error);
    errorAlert.value = getMessageKeyByClerkError(error);
  } finally {
    sendingCode.value = false;
  }
};

// Function to validate the phone number
const validatePhoneNumber = () => {
  const phoneRegex = /^[0-9]{9,15}$/;
  if (!phoneRegex.test(phoneNumber.value)) {
    phoneNumberError.value = true;
    return false;
  }
  phoneNumberError.value = false;
  return true;
};

// Function to handle sending the code with validation
const handlePhoneNumberSubmit = () => {
  if (validatePhoneNumber()) {
    otp.value = '';
    fullPhoneNumber.value = `${selectedCountry.value.dial_code}${phoneNumber.value}`;
    startPhoneVerification(fullPhoneNumber.value);
  }
};

const verifyCode = async () => {
  errorAlert.value = '';
  verificationPending.value = true;

  try {
    const phoneVerifyAttempt = await phoneObj.value.attemptVerification({
      code: otp.value,
    });

    if (phoneVerifyAttempt.verification.status === 'verified') {
      // Set the phone number as reserved for second factor
      phoneObj.value.setReservedForSecondFactor({ reserved: true });
      // Open the dialog to confirm the logout
      isOpenDialog.value = true;
    } else {
      throw new Error('Could not verify phone number');
    }
  } catch (error) {
    errorAlert.value = getMessageKeyByClerkError(error);
  } finally {
    verificationPending.value = false;
  }
};

const handleLogoutConfirmation = (): void => {
  dispatchLogOut(store, {
    messageKey: m.smsEnabledMessage,
    messageType: 'success',
  });
};

const resendCode = async () => {
  if (resendCooldown) {
    alert($t(m.resendCooldownMessage));
    return;
  }

  errorAlert.value = '';
  resendingCode.value = true;
  otp.value = '';
  try {
    await phoneObj.value.prepareVerification();
    codeResent.value = true;
    startResendCooldown();
  } catch (error) {
    errorAlert.value = getMessageKeyByClerkError(error);
  } finally {
    resendingCode.value = false;
  }
};

const submitIfComplete = () => {
  if (!otp.value.match(/^[0-9]*$/)) {
    otp.value = otp.value.replace(/[^0-9]/g, '');
  }
  if (otp.value.length === 6) {
    verifyCode();
  }
};

const handleKeydownOtp = (event: KeyboardEvent) => {
  const charCode = event.charCode ? event.charCode : event.keyCode;
  if (charCode < 48 || charCode > 57) {
    event.preventDefault();
  }
  if (event.key === 'Process' || event.key === 'Unidentified') {
    event.preventDefault();
  }
};

const handleKeypressPhone = (event: KeyboardEvent) => {
  const charCode = event.charCode ? event.charCode : event.keyCode;
  if (charCode < 48 || charCode > 57) {
    event.preventDefault();
  }
  if (charCode === 13) {
    handlePhoneNumberSubmit();
  }
};

// Start the cooldown timer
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

onBeforeUnmount(() => {
  if (cooldownInterval.value !== null) {
    clearInterval(cooldownInterval.value);
  }
});
</script>

<style scoped lang="scss">
.phone-auth-board {
  margin-top: 14vh;
  display: flex;
  flex-direction: column;
  flex-direction: column;
  align-items: flex-start;
  padding: 0px;
}

.phone-number-input {
  display: flex;
  flex-direction: column;
  gap: 1vh;
}

.phone-input-group {
  display: flex;
  align-items: center;
  gap: 10px;
}

.phone {
  width: 358px;
  background-color: rgba(0, 0, 0, 0.06);
}

.country-code-dropdown {
  width: 121px;
  background-color: rgba(0, 0, 0, 0.06);
}

.v-select__selections > span,
.v-list-item__title {
  display: flex;
  align-items: center;
  gap: 8px;
}

.selection-flag-emoji {
  font-size: 1.5em;
  margin-left: 8px;
}

.item-flag-emoji {
  font-size: 1.5em;
  margin-right: 8px;
}

.disclaimer {
  margin-top: 20px;
  font-size: 14px;
  color: rgba(153, 154, 154, 1);
}

.auth-submit {
  display: flex;
  justify-content: flex-start;
}

.phone-auth-board > .row,
.phone-auth-board > .row > .col {
  padding: 0px !important;
  margin: 0px !important;
  flex: 0;
}
.error-alert {
  margin-top: 10px;
}
.button-container {
  margin-top: 20px;
  display: flex;
  gap: 10px;
  width: 100%;
}
.change-number {
  display: block;
  margin-top: 20px;
}
</style>
