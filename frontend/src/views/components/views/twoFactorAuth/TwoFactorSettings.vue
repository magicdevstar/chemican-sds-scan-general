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
      <v-tooltip
        bottom
        close-delay="1000"
        :disabled="isFeatureActive(COMPANY_FEATURES.MANAGE_SMS_AUTHENTICATION)"
      >
        <template #activator="tooltipActivator">
          <span
            v-bind="{ ...tooltipActivator.attrs }"
            v-on="{ ...tooltipActivator.on }"
          >
            <v-switch
              v-model="isSmsAuthEnabled"
              inset
              :disabled="
                !isFeatureActive(COMPANY_FEATURES.MANAGE_SMS_AUTHENTICATION)
              "
              @change="handleToggle('sms')"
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
                      formatInternationalPhoneNumber(user.tfa_phone_number)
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
      :title-text="title"
      :for-activation="isSmsAuthEnabled"
      @closeDialog="resetToggle"
      @openDialog="handleConfirmation"
    />
  </v-row>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import ConfirmDialog from './ConfirmDialog.vue';
import router from '@/router';
import { useUserComposable } from '@/composables/useUser';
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
  smsTwoFactorDescription: 'SMSで送信されるコードで二要素認証を行います。',
  registeredPhoneNumber: '登録済みの2要素認証用電話番号',
  changePhoneInstruction: '変更する場合は機能をオフにして再登録してください',
  smsAuth: 'SMS認証',
  disableSmsAuth: 'SMS認証を無効にする',
});

const { COMPANY_FEATURES, isFeatureActive, generateInactiveMessage } =
  useCompanyFeatureComposable();
const { user, updateCurrentUser2Fa } = useUserComposable();
const isOpenDialog = ref(false);
const isSmsAuthEnabled = ref(Boolean(user.tfa_phone_number));
const title = ref('');
const currentType = ref('');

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
  if (currentType.value === 'sms') {
    isSmsAuthEnabled.value = !isSmsAuthEnabled.value;
  }
  isOpenDialog.value = false;
};

const handleToggle = (type: 'app' | 'sms' | 'email') => {
  currentType.value = type;
  if (type === 'sms') {
    if (isSmsAuthEnabled.value) {
      title.value = $t(sharedMessages.enableSmsAuth);
      isOpenDialog.value = true;
    } else {
      title.value = $t(m.disableSmsAuth);
      isOpenDialog.value = true;
    }
  }
};

const moveToNext = async (): Promise<void> => {
  router.push({ name: 'twoFactorSetup', params: { mode: currentType.value } });
  isOpenDialog.value = false;
};

const handleConfirmation = async (): void => {
  if (currentType.value === 'sms') {
    if (isSmsAuthEnabled.value) {
      moveToNext();
    } else {
      try {
        await updateCurrentUser2Fa({
          patch: { tfa_phone_number: null },
          noNotification: false,
        });
        isOpenDialog.value = false;
        isSmsAuthEnabled.value = false;
      } catch (error) {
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
