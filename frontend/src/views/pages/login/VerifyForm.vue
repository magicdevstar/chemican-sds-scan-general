<template>
  <v-form v-model="isValidForm" @blur="updateIsValidForm">
    <p class="mb-4">
      {{ $t(m.enterOtpMessage, { phoneNumber: hiddenPhoneNumber }) }}<br />
      ({{ $t(m.otpValidity) }})
    </p>
    <p class="mb-0">{{ $t(m.otpLabel) }}</p>
    <v-otp-input
      ref="otpInput"
      length="6"
      inputmode="numeric"
      type="number"
      plain
      name="totp"
      data-cy="totp-input"
      outlined
      autofocus
      :rules="[required, isValidOtp]"
      @input="updateTotpCode"
      @keypress="allowOnlyNumbers"
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue';
import { required, isValidOtp } from '@/lib/rule';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  enterOtpMessage: '{phoneNumber} に送信された認証コードを入力してください',
  otpValidity: '認証コードは15分間有効です',
  otpLabel: '認証コード',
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
});

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:totp', data: string): void;
  (e: 'submit'): void;
}>();

const isValidForm = ref<boolean>(false);
const otpInput = ref<HTMLInputElement | null>(null);

// Generate a partially hidden phone number for display
const hiddenPhoneNumber = computed(() => {
  const phoneNumber = props.phoneNumber;
  const hidden = phoneNumber.slice(0, 3);
  const visible = phoneNumber.slice(3);
  return `${hidden}****${visible.slice(-4)}`;
});

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateTotpCode = (e: string) => {
  emits('update:totp', e);
  if (e && e.length === 6) {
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
