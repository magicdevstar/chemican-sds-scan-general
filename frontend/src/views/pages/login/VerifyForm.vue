<template>
  <v-form :value="isValidForm" @input="updateIsValidForm">
    <p v-if="mode === 'phone_code'" class="mb-4">
      {{ $t(m.enterPhoneOtpMessage, { phoneNumber }) }}<br />
      ({{ $t(m.otpValidity) }})
    </p>
    <p v-else-if="mode === 'totp'" class="mb-4">{{ $t(m.enterTotpMessage) }}</p>
    <p v-else-if="mode === 'backup_code'" class="mb-4">
      {{ $t(m.enterBackupCodeMessage) }}
    </p>
    <p v-else-if="mode === 'password'" class="mb-4">
      {{ $t(m.enterPasswordToProceed) }}
    </p>
    <v-otp-input
      v-if="mode === 'totp' || mode === 'phone_code'"
      ref="otpInput"
      length="6"
      inputmode="numeric"
      type="number"
      plain
      name="totp"
      data-cy="totp-input"
      outlined
      autofocus
      :value="verificationToken"
      :disabled="disabled"
      :rules="[required, isValidOtp]"
      @input="updateValue"
      @keypress="allowOnlyNumbers"
    />
    <v-text-field
      v-else-if="mode === 'backup_code'"
      ref="otpInput"
      :rules="[required, isValidLength(8)]"
      :disabled="disabled"
      :label="$t(m.recoveryCodeLabel)"
      :hint="$t(m.onlyOnce)"
      :value="verificationToken"
      persistent-hint
      data-cy="backup-code-input"
      outlined
      autofocus
      @input="updateValue"
    />
    <v-text-field
      v-else-if="mode === 'password'"
      ref="otpInput"
      :rules="[required]"
      :disabled="disabled"
      :type="showPassword ? 'text' : 'password'"
      :append-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
      :value="verificationToken"
      data-cy="password-input"
      outlined
      dense
      autofocus
      @input="updateValue"
      @click:append="showPassword = !showPassword"
      @keydown.enter="handleEnterKeyPress"
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { required, isValidOtp, isValidLength } from '@/lib/rule';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  enterPhoneOtpMessage:
    '続行するには、{phoneNumber} に送信された認証コードを入力してください',
  enterTotpMessage:
    '続行するには、認証アプリ（Google Authenticatorなど）に表示された6桁のコードを入力してください',
  otpValidity: '認証コードは10分間有効です',
  recoveryCodeLabel: 'リカバリーコード',
  enterBackupCodeMessage:
    '二要素認証を完了するために、以前保存したリカバリーコードのいずれかを使用してください',
  onlyOnce: '各リカバリーコードは1回のみ使用できます',
  enterPasswordToProceed:
    '二要素認証を有効にするため、ケミカンのログインパスワードを入力してください',
});

const props = defineProps({
  verificationToken: {
    type: String,
    required: true,
  },
  phoneNumber: {
    type: String,
    required: true,
  },
  disabled: {
    type: Boolean,
    default: false,
  },
  mode: {
    type: String,
    required: true,
  },
  isValidForm: {
    type: Boolean,
    default: false,
  },
});

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:verificationToken', data: string): void;
  (e: 'submit'): void;
}>();

const otpInput = ref<HTMLInputElement | null>(null);
const showPassword = ref(false);

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const handleEnterKeyPress = (e: KeyboardEvent) => {
  e.preventDefault();
  emits('submit');
};

const updateValue = (e: string) => {
  const completeLength = props.mode === 'backup_code' ? 8 : 6;
  emits('update:verificationToken', e);
  if (props.mode !== 'password' && e && e.length === completeLength) {
    emits('submit');
  }
};

const allowOnlyNumbers = (event: KeyboardEvent) => {
  const charCode = event.charCode ? event.charCode : event.keyCode;
  if (charCode < 48 || charCode > 57) {
    event.preventDefault();
  }
  if (event.key === 'Process' || event.key === 'Unidentified') {
    event.preventDefault();
  }
};

onMounted(() => {
  // Make sure the input is focused when the component is mounted
  setTimeout(() => {
    otpInput.value?.focus();
  }, 100);
});
</script>
