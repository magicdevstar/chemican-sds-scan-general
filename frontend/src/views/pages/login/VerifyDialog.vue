<template>
  <v-dialog v-model="visible" width="480" persistent>
    <v-card style="color: #000 !important">
      <v-card-title class="text-h5 lighten-2 title">
        {{ $t(m.enterVerificationCodeToProceed) }}
      </v-card-title>

      <!-- Loading State -->
      <div
        v-if="isInitializing"
        class="d-flex justify-center align-center flex-column text-center py-8"
      >
        <v-progress-circular
          color="primary"
          indeterminate
        ></v-progress-circular>
        <span v-if="!isInitializing" class="text-h7 mt-4">
          {{ $t(sharedMessages.verifyingAccount) }}
        </span>
      </div>

      <!-- Alert Messages -->
      <div
        v-if="!isInitializing && (codeResent || errorAlert)"
        class="px-4 pt-2"
      >
        <v-alert v-if="codeResent" type="success">
          {{ $t(sharedMessages.codeResent) }}
        </v-alert>
        <v-alert v-if="errorAlert" type="error">
          {{ errorAlert }}
        </v-alert>
      </div>

      <!-- Form Content -->
      <div v-if="!isInitializing" class="form-wrapper">
        <v-card-text class="pb-0">
          <VerifyForm
            :verification-token="verificationToken"
            :phone-number="props.tfaPhoneNumber"
            :disabled="resendRequired"
            :mode="mode"
            :is-valid-form.sync="isValidForm"
            @update:verificationToken="updateVerificationToken"
            @update:isValidForm="isValidForm = $event"
            @submit="verifyCode"
          />
        </v-card-text>

        <!-- Resend Code Button for Phone Mode -->
        <v-card-text v-if="mode === 'phone_code'" class="pt-0 pb-0">
          <v-btn
            color="primary"
            text
            small
            width="100%"
            :loading="resendingCode"
            :disabled="waitForCooldown"
            @click="resendCode"
          >
            {{
              waitForCooldown
                ? $t(sharedMessages.resendWait, { seconds: cooldownTimeLeft })
                : $t(sharedMessages.resendCode)
            }}
          </v-btn>
        </v-card-text>

        <!-- Alternative Methods -->
        <v-card-text v-if="showAlternatives" class="pt-4 pb-0">
          <v-btn
            v-if="mode === 'totp'"
            color="primary"
            text
            small
            width="100%"
            @click="switchMode('phone_code')"
          >
            {{ $t(sharedMessages.useSmsCode) }}
          </v-btn>
          <v-btn
            v-if="mode === 'phone_code'"
            text
            small
            color="primary"
            width="100%"
            @click="switchMode('totp')"
          >
            {{ $t(sharedMessages.useTotp) }}
          </v-btn>
        </v-card-text>

        <!-- Backup Codes Option -->
        <v-card-text
          v-if="canUseBackupCodes && mode !== 'password'"
          class="pt-2 pb-0"
        >
          <p
            v-if="canUseBackupCodes && mode !== 'backup_code'"
            class="text-center small mb-2"
          >
            {{ $t(sharedMessages.lostAccessToDevice) }}
            <button class="link-like" @click="switchMode('backup_code')">
              {{ $t(sharedMessages.useBackupCode) }}
            </button>
          </p>
          <p v-if="mode === 'backup_code'" class="text-center small mb-2">
            <button class="link-like" @click="switchMode('default')">
              {{ $t(sharedMessages.goBackToNormalTfa) }}
            </button>
          </p>
        </v-card-text>
      </div>

      <v-divider v-if="!isInitializing"></v-divider>

      <v-card-actions v-if="!isInitializing">
        <v-spacer></v-spacer>
        <v-btn
          class="font-weight-bold"
          color="cancel"
          text
          @click="handleCancelAction"
        >
          {{ $t(sharedMessages.cancel) }}
        </v-btn>
        <v-btn
          color="primary"
          depressed
          :loading="isVerifying"
          :disabled="!isValidForm || resendRequired"
          @click="verifyCode"
        >
          {{ $t(m.confirm) }}
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { computed, watch, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import { useVerification } from '@/composables/useVerification';
import VerifyForm from '@/views/pages/login/VerifyForm.vue';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  enterVerificationCodeToProceed: '認証コードを入力してください',
  confirm: '確認',
});

const props = defineProps({
  isOpen: {
    type: Boolean,
    required: true,
  },
  tfaPhoneNumber: {
    type: String,
    required: true,
  },
  availableTfaMethods: {
    type: Array,
    default: () => ['totp', 'phone_code'],
  },
});

const isValidForm = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'verificationSuccess'): void;
  (e: 'cancel'): void;
}>();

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
  showAlternatives,
  canUseBackupCodes,
  verifyCode,
  resendCode,
  switchMode,
  updateVerificationToken,
  resetForm,
  initializeVerification,
} = useVerification({
  isDialog: true,
  availableMethods: props.availableTfaMethods,
  onSuccess: () => {
    emits('verificationSuccess');
  },
});

const handleCancelAction = () => {
  resetForm();
  emits('cancel');
};

const visible = computed(() => props.isOpen);

// Initialize when dialog opens
watch(
  () => props.isOpen,
  (isOpen) => {
    if (isOpen) {
      resetForm();
      initializeVerification();
    }
  },
  { immediate: true }
);
</script>

<style lang="scss" scoped>
.title {
  background-color: #e9e9e9;
  color: #3d7a64;
  font-weight: 700 !important;
}

.form-wrapper {
  padding: 0 8px;
}

button.link-like {
  color: #3d7a64;
  text-decoration: underline;
  cursor: pointer;
  background: none;
  border: none;
  padding: 0;
}
</style>
