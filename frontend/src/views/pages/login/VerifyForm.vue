<template>
  <v-form v-model="isValidForm" @blur="updateIsValidForm">
    <p v-if="mode === 'phone_code'" class="mb-4">
      {{ $t(m.enterPhoneOtpMessage, { phoneNumber }) }}<br />
      ({{ $t(m.otpValidity) }})
    </p>
    <p v-else-if="mode === 'totp'" class="mb-4">{{ $t(m.enterTotpMessage) }}</p>
    <p v-else class="mb-4">{{ $t(m.enterBackupCodeMessage) }}</p>
    <v-otp-input
      v-if="mode !== 'backup_code'"
      ref="otpInput"
      length="6"
      inputmode="numeric"
      type="number"
      plain
      name="totp"
      data-cy="totp-input"
      outlined
      autofocus
      :value="totp"
      :disabled="disabled"
      :rules="[required, isValidOtp]"
      @input="updateTotpCode"
      @keypress="allowOnlyNumbers"
    />
    <v-text-field
      v-else
      ref="otpInput"
      :rules="[required, isValidLength(8)]"
      :disabled="disabled"
      :label="$t(m.recoveryCodeLabel)"
      :hint="$t(m.onlyOnce)"
      :value="totp"
      persistent-hint
      data-cy="backup-code-input"
      outlined
      autofocus
      @input="updateTotpCode"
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
    '{phoneNumber} に送信された認証コードを入力してください',
  enterTotpMessage:
    '認証アプリ（Google Authenticatorなど）に表示された6桁のコードを入力してください',
  otpValidity: '認証コードは10分間有効です',
  recoveryCodeLabel: 'リカバリーコード',
  enterBackupCodeMessage:
    '二要素認証を完了するために、以前保存したリカバリーコードのいずれかを使用してください',
  onlyOnce: '各リカバリーコードは1回のみ使用できます',
});

const props = defineProps({
  totp: {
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
});

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:totp', data: string): void;
  (e: 'submit'): void;
}>();

const isValidForm = ref<boolean>(false);
const otpInput = ref<HTMLInputElement | null>(null);

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateTotpCode = (e: string) => {
  const completeLength = props.mode === 'backup_code' ? 8 : 6;
  emits('update:totp', e);
  if (e && e.length === completeLength) {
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
