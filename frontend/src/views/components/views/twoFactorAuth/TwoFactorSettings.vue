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
                  <div class="sub-title">{{ $t(sharedMessages.useTotp) }}</div>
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
      :is-open="isConfirmDialogOpen.isOpen"
      :for-activation="isConfirmDialogOpen.forActivation"
      :mode="isConfirmDialogOpen.mode"
      @closeDialog="resetToggle"
      @openDialog="handleConfirmation"
    />
    <PasswordDialog
      :is-open="isPasswordDialogOpen"
      @closeDialog="isPasswordDialogOpen = false"
      @openDialog="isPasswordDialogOpen = true"
      @submit="handlePasswordConfirmation"
      @cancel="handlePasswordCancellation"
    />
  </v-row>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';
import clerk, { getMessageKeyByClerkError } from '@/lib/clerk';
import ConfirmDialog from './ConfirmDialog.vue';
import PasswordDialog from '@/views/pages/login/PasswordDialog.vue';
import router from '@/router';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import { commitAddNotification } from '@/store/main/mutations';
import { store } from '@/store/index';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  setupTwoFactorAuth: '二要素認証を設定する',
  securityEnhancement:
    'パスワードと認証コードの両方で確認を行うことで、セキュリティを強化します。',
  useSMS: 'SMSを使う',
  totpTwoFactorDescription:
    'Google AuthenticatorやMicrosoft Authenticatorなどの認証アプリを使って二要素認証を行います。',
  smsTwoFactorDescription: 'SMSで送信されるコードで二要素認証を行います。',
  registeredPhoneNumber: '登録済みの二要素認証用電話番号',
  changePhoneInstruction: '変更する場合は機能をオフにして再登録してください',
  smsAuth: 'SMS認証',
  recommended: '推奨',
  tfaUpdated: '二要素認証の設定を更新しました',
  authenticatorEnabledInfo: 'Authenticator App認証が有効になっています。',
});

const { COMPANY_FEATURES, isFeatureActive, generateInactiveMessage } =
  useCompanyFeatureComposable();
const isConfirmDialogOpen = ref({});
const isPasswordDialogOpen = ref(false);
const passwordConfirmResolver = ref<() => void | undefined>(undefined);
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
  isConfirmDialogOpen.value = { ...isConfirmDialogOpen.value, isOpen: false };
};

const handleToggle = (type: 'totp' | 'phone_code' | 'email') => {
  currentType.value = type;

  if (type === 'phone_code') {
    isConfirmDialogOpen.value = {
      isOpen: true,
      forActivation: !isSmsAuthEnabled.value,
      mode: 'phone_code',
    };
  } else if (type === 'totp') {
    isConfirmDialogOpen.value = {
      isOpen: true,
      forActivation: !isTotpEnabled.value,
      mode: 'totp',
    };
  }
};

const moveToNext = async (): Promise<void> => {
  router.push({ name: 'twoFactorSetup', params: { mode: currentType.value } });
  isConfirmDialogOpen.value = { ...isConfirmDialogOpen.value, isOpen: false };
};

const reverifyAuth = async (): Promise<void> => {
  // Prompt for the password if the session is older than 10 minutes
  if (!clerk.session || clerk.session.factorVerificationAge[0] >= 10) {
    await clerk.session.startVerification({
      status: 'pending',
      level: 'first_factor',
    });
    await new Promise((resolve) => {
      isPasswordDialogOpen.value = true;
      passwordConfirmResolver.value = resolve;
    });
  }
};

const handlePasswordCancellation = (): void => {
  isPasswordDialogOpen.value = false;
  passwordConfirmResolver.value = undefined;
};

const handlePasswordConfirmation = async (password: string): Promise<void> => {
  try {
    await clerk.session.attemptFirstFactorVerification({
      strategy: 'password',
      password,
    });
    passwordConfirmResolver.value();
    passwordConfirmResolver.value = undefined;
  } catch (error) {
    commitAddNotification(store, {
      content: getMessageKeyByClerkError(error),
      color: 'error',
    });
  }
};

const handleConfirmation = async (): void => {
  isConfirmDialogOpen.value = { ...isConfirmDialogOpen.value, isOpen: false };
  await reverifyAuth();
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
