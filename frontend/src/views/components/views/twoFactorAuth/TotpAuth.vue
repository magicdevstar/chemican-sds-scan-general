<template>
  <v-col class="totp-auth-board">
    <!-- Step 1: Add TOTP -->
    <v-row v-if="currentStep === 'add'" class="totp-setup">
      <p>
        <span class="step-title">
          {{ $t(m.addStepTitle) }}
        </span>
        {{ $t(m.addStepInstruction) }}
      </p>

      <div class="qr-code-container">
        <qrcode-vue :value="totpUri" :size="150" level="L"></qrcode-vue>
      </div>

      <div class="secret-container">
        <v-text-field
          v-model="totpSecret"
          readonly
          :label="$t(m.secretKey)"
          underlined
          dense
          type="text"
          class="uri-display"
        ></v-text-field>
        <v-btn
          color="primary"
          small
          text
          class="copy-button"
          @click="copySecretKey"
        >
          <v-icon small>mdi-content-copy</v-icon>
          {{ $t(sharedMessages.copy) }}</v-btn
        >
      </div>

      <hr class="separator" />

      <div class="otp-container">
        <p>
          <span class="step-title">
            {{ $t(m.setupTitle) }}
          </span>
          {{ $t(m.setupInstructions) }}
        </p>
        <v-otp-input
          ref="totpInput"
          v-model="totpCode"
          type="number"
          inputmode="numeric"
          length="6"
          plain
          autofocus
          @input="submitIfComplete"
          @keydown="handleKeydownOtp"
        ></v-otp-input>
      </div>

      <!-- Error Alert -->
      <v-alert v-if="errorAlert" type="error" class="error-alert">{{
        errorAlert
      }}</v-alert>

      <div class="button-container">
        <v-btn
          color="primary"
          :disabled="totpCode.length < 6"
          :loading="verificationPending"
          @click="verifyTotpCode"
        >
          {{ $t(m.verifyCode) }}
        </v-btn>
      </div>
    </v-row>

    <!-- Step 2: Backup Codes -->
    <v-row v-if="currentStep === 'backupcodes'" class="backup-codes">
      <div class="backup-codes-container">
        <p>
          <span class="step-title">{{ $t(m.backupCodesTitle) }}</span>
          <strong>{{ $t(m.optionalRecoveryCodeSegment) }}</strong
          ><br />
          {{ $t(m.backupCodesInstructions) }}<br />
          <i18n :path="m.looseBackupCodes" tag="span">
            <strong>{{ $t(m.looseBackupCodesSegment) }}</strong>
          </i18n>
          <br />
          {{ $t(m.keepInSecurePlace) }}<br />
          {{ $t(m.onlyOnce) }}
        </p>
        <div class="codes-list">
          <div v-for="(code, index) in backupCodes" :key="index">
            {{ code }}
          </div>
        </div>
        <div class="retrieval-buttons">
          <!-- download, copy, print buttons -->
          <v-btn small @click="downloadBackupCodes">
            <v-icon small>mdi-download</v-icon>
            {{ $t(sharedMessages.download) }}
          </v-btn>
          <v-btn small @click="copyBackupCodes">
            <v-icon small>mdi-content-copy</v-icon>
            {{ $t(sharedMessages.copy) }}
          </v-btn>
          <v-btn small @click="printBackupCodes">
            <v-icon small>mdi-printer</v-icon>
            {{ $t(m.print) }}
          </v-btn>
        </div>
      </div>

      <div class="button-container">
        <v-btn color="primary" @click="completeTotpSetup">
          {{ $t(m.finishSetup) }}
        </v-btn>
      </div>
    </v-row>

    <!-- Logout Confirmation Dialog -->
    <LogoutConfirmDialog
      :is-open="showLogoutConfirmDialog"
      :title-text="$t(sharedMessages.tfaCompleted)"
      @openDialog="handleLogoutConfirmation"
    />

    <!-- Recovery code warning dialog -->
    <v-dialog v-model="showRecoveryCodeWarningDialog" width="680">
      <v-card style="color: #000 !important">
        <v-card-title class="text-h5 lighten-2 modal-title">{{
          $t(m.recoveryCodeTitle)
        }}</v-card-title>
        <v-card-text class="py-5">
          <p>{{ $t(m.recoveryCodeMessage) }}</p>
        </v-card-text>
        <v-divider></v-divider>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn
            color="cancel"
            text
            @click="showRecoveryCodeWarningDialog = false"
          >
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-btn color="primary" @click="handleRecoveryCodeAction">
            {{ $t(m.recoveryCodeButton) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-col>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import QrcodeVue from 'qrcode.vue';
import router from '@/router';
import { isClerkAPIResponseError } from '@clerk/clerk-js';
import clerk, {
  getMessageKeyByClerkError,
  getClerkErrorCode,
} from '@/lib/clerk';
import { dispatchLogOut } from '@/store/main/actionsMain';
import { commitAddNotification } from '@/store/main/mutations';
import { store } from '@/store/index';
import { defineMessages } from '@/lib/i18n';
import { i18n as i18nModule } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import LogoutConfirmDialog from './LogoutConfirmDialog.vue';

const $t = i18nModule.t.bind(i18nModule);

const m = defineMessages({
  addStepTitle: '1.QRコードの読み取り',
  addStepInstruction:
    'QRコードをスキャンするか、キーを認証アプリに入力して6桁のコードを取得してください',
  setupTitle: '2.認証コードの入力',
  setupInstructions: '認証アプリに表示される6桁のコードを入力してください',
  verifyCode: 'コードを確認',
  optionalRecoveryCodeSegment:
    'リカバリーコードの保存は任意ですが、強く推奨します。',
  backupCodesTitle: '3.リカバリーコードの保存 (任意）',
  looseBackupCodesSegment:
    '他に復旧手段がない場合、アカウントにアクセスできなくなる可能性があります。',
  backupCodesInstructions:
    'このコードは、スマートフォンの紛失や認証アプリが使えなくなった際にログインを復元するために利用できます。',
  looseBackupCodes: '保存しなくても認証は可能ですが、{0}',
  keepInSecurePlace:
    'パスワード管理ツールや紙など、安全な場所に保管することをおすすめします。',
  onlyOnce: '※この画面は一度しか表示されません。',
  finishSetup: '設定を完了する',
  recoveryCodeTitle: 'リカバリーコードを保存しましたか？',
  recoveryCodeMessage:
    'リカバリーコードを安全な場所に保存してください。この画面の後、再取得はできません。',
  recoveryCodeButton: 'コードを保存しました',
  secretKey: 'キー',
  print: '印刷',
});

type AddTotpSteps = 'add' | 'backupcodes';

const currentStep = ref<AddTotpSteps>('add');
const totpUri = ref<string | null>(null);
const totpSecret = ref<string | null>(null);
const totpCode = ref('');
const totpInput = ref(null);
const verificationPending = ref(false);
const errorAlert = ref('');
const showLogoutConfirmDialog = ref(false);
const showRecoveryCodeWarningDialog = ref(false);
const backupCodes = ref<string[]>([]);

const emits = defineEmits<{
  (e: 'sendCode'): void;
}>();

const createTotp = async () => {
  try {
    const totp = await clerk.user.createTOTP();
    totpUri.value = totp.uri || null;
    totpSecret.value = totp.secret || null;
  } catch (error) {
    if (getClerkErrorCode(error) === 'totp_already_enabled') {
      currentStep.value = 'backupcodes';
      emits('sendCode');
      const codeRes = await clerk.user.createBackupCode();
      if (!codeRes.codes) {
        throw new Error('No backup codes returned from Clerk');
      }
      backupCodes.value = codeRes.codes;
    } else if (getClerkErrorCode(error) === 'session_reverification_required') {
      commitAddNotification(store, {
        content: getMessageKeyByClerkError(error),
        color: 'error',
      });
      router.push({ name: 'user' });
    } else if (isClerkAPIResponseError(error)) {
      // Handle other Clerk API errors
      errorAlert.value = getMessageKeyByClerkError(error);
    } else {
      console.error(error);
      errorAlert.value = getMessageKeyByClerkError(error);
    }
  }
};

const submitIfComplete = () => {
  if (!totpCode.value.match(/^[0-9]*$/)) {
    totpCode.value = totpCode.value.replace(/[^0-9]/g, '');
  }
  if (totpCode.value.length === 6 && !verificationPending.value) {
    verifyTotpCode();
  }
};

const handleKeydownOtp = (event: KeyboardEvent) => {
  const allowedKeys = ['Backspace', 'Delete'];
  const isDigit = /^\d$/.test(event.key);
  const isProcessKey = event.key === 'Process' || event.key === 'Unidentified';

  if ((!isDigit && !allowedKeys.includes(event.key)) || isProcessKey) {
    event.preventDefault();
  }
};

const copySecretKey = () => {
  if (totpSecret.value) {
    navigator.clipboard.writeText(totpSecret.value);
  }
};

const refreshBlocker = (event: BeforeUnloadEvent) => {
  event.preventDefault();
  event.returnValue = '';
};

const downloadBackupCodes = () => {
  const blob = new Blob([backupCodes.value.join('\n')], { type: 'text/plain' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'backup-codes.txt';
  a.click();
  URL.revokeObjectURL(url);
};

const copyBackupCodes = () => {
  navigator.clipboard.writeText(backupCodes.value.join('\n'));
};

const printBackupCodes = () => {
  const printWindow = window.open('', '_blank');
  if (printWindow) {
    printWindow.document.write(`<pre>${backupCodes.value.join('\n')}</pre>`);
    printWindow.print();
  }
};

const verifyTotpCode = async () => {
  errorAlert.value = '';
  verificationPending.value = true;

  try {
    const verifyRes = await clerk.user.verifyTOTP({ code: totpCode.value });

    if (!verifyRes) {
      throw new Error('No response returned from Clerk');
    }
    if (!verifyRes.backupCodes || verifyRes.backupCodes.length === 0) {
      // No backup codes were returned, this means that the codes have already been
      // generated at an earlier TFA setup and are still active. In this case, we
      // should explicitly generate new backup codes.
      const codeRes = await clerk.user.createBackupCode();
      if (!codeRes.codes) {
        throw new Error('No backup codes returned from Clerk');
      }
      backupCodes.value = codeRes.codes;
    } else {
      backupCodes.value = verifyRes.backupCodes;
    }
    currentStep.value = 'backupcodes';
    // Show a warning when refreshing the page after TOTP setup
    window.addEventListener('beforeunload', refreshBlocker);

    emits('sendCode');
  } catch (error) {
    if (getClerkErrorCode(error) === 'session_reverification_required') {
      commitAddNotification(store, {
        content: getMessageKeyByClerkError(error),
        color: 'error',
      });
      router.push({ name: 'user' });
      return;
    }
    console.error(error);
    totpInput.value?.focus();
    errorAlert.value =
      getMessageKeyByClerkError(error) || $t(sharedMessages.tfaInvalidCode);
  } finally {
    verificationPending.value = false;
  }
};

const completeTotpSetup = () => {
  showRecoveryCodeWarningDialog.value = true;
};

const handleRecoveryCodeAction = () => {
  console.log('Recovery code action');
  showRecoveryCodeWarningDialog.value = false;
  showLogoutConfirmDialog.value = true;
};

const handleLogoutConfirmation = (): void => {
  window.removeEventListener('beforeunload', refreshBlocker);
  dispatchLogOut(store, { tfaCompleted: true });
};

// Initialize TOTP creation when the component is mounted
createTotp();
</script>

<style scoped lang="scss">
.retrieval-buttons {
  display: flex;
  gap: 10px;
}

.separator {
  background-color: #e9e9e9;
  height: 1px;
  border: none;
}

.secret-container {
  display: flex;
  gap: 10px;
}

.totp-setup {
  display: flex;
  flex-direction: column;
  gap: 40px;
  flex: 0 0 auto;
}

.step-title {
  font-size: 20px;
  color: #363636;
  font-weight: bold;
  display: block;
  margin-bottom: 10px;
}

.totp-auth-board {
  max-width: 500px;
  margin: 40px auto;
  justify-content: center;
  display: flex;
  flex-direction: column;
}

.totp-uri-container {
  width: 100%;
}

.qr-code-container {
  margin-bottom: 20px;
  border: 1px solid #d5d5d5;
  padding: 10px;
  line-height: 0;
  width: fit-content;
}

.button-container {
  display: flex;
  gap: 10px;
}

.backup-codes {
  flex: 0 0 auto;
  gap: 40px;
}

.backup-codes-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
  .codes-list {
    background-color: #f0f0f0;
    display: grid;
    grid-template-columns: repeat(3, 1fr);

    div {
      padding: 15px 10px;
      text-align: center;
      font-family: monospace;
      font-size: 14px;
    }
  }
}
.phone-auth-board {
  margin-top: 14vh;
  display: flex;
  flex-direction: column;
  flex-direction: column;
  align-items: center;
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
  margin: 0;
}

.modal-title {
  background-color: #e9e9e9;
  color: #3d7a64;
  font-weight: 700 !important;
}
</style>
