<template>
  <v-row>
    <v-col cols="12">
      <div class="title text-left mt-8">
        {{ $t(m.setupTwoFactorAuth) }}
      </div>
      <div class="text mt-4">
        {{ $t(m.securityEnhancement) }}
      </div>
    </v-col>

    <v-col cols="12">
      <v-divider />
      <v-tooltip bottom close-delay="1000" :disabled="mayUse2FA">
        <template #activator="tooltipActivator">
          <span
            v-bind="{ ...tooltipActivator.attrs }"
            v-on="{ ...tooltipActivator.on }"
          >
            <v-switch
              v-model="isTotpEnabled"
              inset
              readonly
              :disabled="!mayUse2FA"
              @click="mayUse2FA && handleToggle('totp')"
            >
              <template #label>
                <div>
                  <div class="sub-title">{{ $t(m.useTotp) }}</div>
                  <div v-if="!isTotpEnabled" class="text mt-2">
                    {{ $t(m.totpTwoFactorDescription) }}
                  </div>
                  <div v-else class="text mt-2">
                    {{ $t(m.authenticatorEnabledInfo) }}
                  </div>
                </div>
              </template>
            </v-switch>
          </span>
        </template>
        <div class="text-pre-line">
          {{ generateInactiveMessage($t(m.totpAuth)) }}
        </div>
      </v-tooltip>
      <v-divider />
      <v-tooltip bottom close-delay="1000" :disabled="mayUse2FA">
        <template #activator="tooltipActivator">
          <span
            v-bind="{ ...tooltipActivator.attrs }"
            v-on="{ ...tooltipActivator.on }"
          >
            <v-switch
              v-model="isSmsAuthEnabled"
              inset
              readonly
              :disabled="!mayUse2FA"
              @click="mayUse2FA && handleToggle('phone_code')"
            >
              <template #label>
                <div>
                  <div class="sub-title">{{ $t(m.useSMS) }}</div>
                  <div v-if="!isSmsAuthEnabled" class="text mt-2">
                    {{ $t(m.smsTwoFactorDescription) }}
                  </div>
                  <div v-else class="text mt-2">
                    {{ $t(m.registeredPhoneNumber) }}:
                    {{
                      formatInternationalPhoneNumber(
                        mfaPhoneNumbers[0]?.phoneNumber
                      )
                    }}（{{ $t(m.changePhoneInstruction) }}）
                  </div>
                </div>
              </template>
            </v-switch>
          </span>
        </template>
        <div class="text-pre-line">
          {{ generateInactiveMessage($t(m.smsAuth)) }}
        </div>
      </v-tooltip>
    </v-col>
    <ConfirmDialog
      :is-open="isOpenDialog"
      :title-key="dialogTitle"
      :message-key="dialogMessage"
      :for-activation="!isSmsAuthEnabled"
      @closeDialog="resetToggle"
      @openDialog="handleConfirmation"
    />
  </v-row>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';
import clerk from '@/lib/clerk';
import ConfirmDialog from './ConfirmDialog.vue';
import router from '@/router';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import { commitAddNotification } from '@/store/main/mutations';
import { store } from '@/store/index';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  setupTwoFactorAuth: '二要素認証を設定する（有償カスタマイズ必要）',
  securityEnhancement:
    'パスワードと認証コードの両方で確認を行うことで、セキュリティを強化します。',
  useSMS: 'SMSを使う',
  useTotp: 'Authenticator Appを使う',
  totpTwoFactorDescription:
    'Authenticator Appで生成されるコードで二要素認証を行います。',
  smsTwoFactorDescription: 'SMSで送信されるコードで二要素認証を行います。',
  registeredPhoneNumber: '登録済みの2要素認証用電話番号',
  changePhoneInstruction: '変更する場合は機能をオフにして再登録してください',
  smsAuth: 'SMS認証',
  totpAuth: 'Authenticator App認証',
  disableSmsAuth: 'SMS認証を無効にする',
  disableTotpAuth: 'Authenticator App認証を無効にする',
  tfaUpdated: '2段階認証の設定を更新しました',
  dialogActivationMessage: '二要素認証を設定完了した後に、{loginInfo}',
  dialogDeactivateTfa:
    '二要素認証を無効にすると、アカウントのセキュリティが低下します。本当に無効にしますか？',
  dialogDeactivateSmsAuth:
    'SMS認証を無効にすると、アカウントのセキュリティが低下します。本当に無効にしますか？',
  dialogDeactivateTotpAuth:
    'Authenticator App認証を無効にすると、アカウントのセキュリティが低下します。本当に無効にしますか？',
  authenticatorEnabledInfo: 'Authenticator App認証が有効になっています。',
});

const { COMPANY_FEATURES, isFeatureActive, generateInactiveMessage } =
  useCompanyFeatureComposable();
const isOpenDialog = ref(false);
const dialogTitle = ref('');
const dialogMessage = ref('');
const currentType = ref('');
const clerkUser = ref(clerk.user);
const mayUse2FA = computed(() =>
  isFeatureActive(COMPANY_FEATURES.MANAGE_SMS_AUTHENTICATION)
);
const mfaPhoneNumbers = computed(() =>
  clerkUser.value.phoneNumbers
    .filter((ph) => ph.verification.status === 'verified')
    .filter((ph) => ph.reservedForSecondFactor)
    .sort((ph) => (ph.reservedForSecondFactor ? -1 : 1))
);
const isSmsAuthEnabled = computed(() => mfaPhoneNumbers.value.length > 0);
const isTotpEnabled = computed(() => clerkUser.value.totpEnabled);

const formatInternationalPhoneNumber = (
  phoneNumber: string | undefined
): string => {
  if (!phoneNumber) return '';

  if (phoneNumber.startsWith('+81')) {
    return phoneNumber.replace(/(\d{2})(\d{2})(\d{4})(\d{4})/, '$1-$2-$3-$4');
  }
  return phoneNumber.replace(/(\d{2})(\d{3})(\d{4})(\d*)/, '$1-$2-$3-$4');
};

const resetToggle = (): void => {
  isOpenDialog.value = false;
};

const handleToggle = (type: 'totp' | 'phone_code' | 'email') => {
  currentType.value = type;
  if (type === 'phone_code') {
    if (!isSmsAuthEnabled.value) {
      dialogTitle.value = sharedMessages.enableSmsAuth;
      dialogMessage.value = m.dialogActivationMessage;
      isOpenDialog.value = true;
    } else {
      dialogTitle.value = m.disableSmsAuth;
      if (!isTotpEnabled.value) {
        dialogMessage.value = m.dialogDeactivateTfa;
      } else {
        dialogMessage.value = m.dialogDeactivateSmsAuth;
      }
      isOpenDialog.value = true;
    }
  } else if (type === 'totp') {
    if (!isTotpEnabled.value) {
      dialogTitle.value = sharedMessages.enableTotpAuth;
      dialogMessage.value = m.dialogActivationMessage;
      isOpenDialog.value = true;
    } else {
      dialogTitle.value = m.disableTotpAuth;
      if (!isSmsAuthEnabled.value) {
        dialogMessage.value = m.dialogDeactivateTfa;
      } else {
        dialogMessage.value = m.dialogDeactivateTotpAuth;
      }
      isOpenDialog.value = true;
    }
  }
};

const moveToNext = async (): Promise<void> => {
  router.push({ name: 'twoFactorSetup', params: { mode: currentType.value } });
  isOpenDialog.value = false;
};

const handleConfirmation = async (): void => {
  if (currentType.value === 'phone_code') {
    if (!isSmsAuthEnabled.value) {
      moveToNext();
    } else {
      try {
        const tfaPhoneNumber = clerk.user.phoneNumbers.find(
          (a) => a.reservedForSecondFactor
        );
        if (!tfaPhoneNumber) {
          throw new Error(
            'User requested tfa phone number deletion but no phone number found in Clerk'
          );
        }
        await tfaPhoneNumber.destroy();
        commitAddNotification(store, {
          messageKey: m.tfaUpdated,
          color: 'success',
        });
        isOpenDialog.value = false;
        // Reload user data
        clerkUser.value = clerk.user;
      } catch (error) {
        console.log(error);
        commitAddNotification(store, {
          content: $t(sharedMessages.genericError),
          color: 'error',
        });
      }
    }
  } else if (currentType.value === 'totp') {
    if (!isTotpEnabled.value) {
      moveToNext();
    } else {
      try {
        await clerk.user.disableTOTP();
        commitAddNotification(store, {
          messageKey: m.tfaUpdated,
          color: 'success',
        });
        isOpenDialog.value = false;
        // Reload user data
        clerkUser.value = clerk.user;
      } catch (error) {
        console.log(error);
        commitAddNotification(store, {
          content: $t(sharedMessages.genericError),
          color: 'error',
        });
      }
    }
  }
};
</script>

<style scoped lang="scss">
.title {
  color: #000;
  font-weight: 900 !important;
  line-height: 20px;
  font-size: 22px;
  font-family: 'Roboto', sans-serif;
}

.sub-title {
  color: #000;
  font-weight: 900;
  line-height: 20px;
  font-size: 18px;
  font-family: 'Roboto', sans-serif;
}

.text {
  color: #393939;
  font-weight: 400;
  font-size: 18px;
}

.sub-tag {
  line-height: 20px;
  font-size: 16px;
  font-weight: 400;
  padding: 2px;
}
</style>
