<template>
  <v-row>
    <v-col cols="12">
      <div class="title text-left mt-8">
        二要素認証を設定する（有償カスタマイズ必要）
      </div>
      <div class="text mt-4">
        パスワードと認証コードの両方で確認を行うことで、セキュリティを強化します。
      </div>
    </v-col>

    <v-col cols="12">
      <v-divider />
      <v-tooltip
        bottom
        close-delay="1000"
        :disabled="
          isFeatureActive(COMPANY_FEATURES.MANAGE_MULTI_FACTOR_AUTHENTICATION)
        "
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
                !isFeatureActive(
                  COMPANY_FEATURES.MANAGE_MULTI_FACTOR_AUTHENTICATION
                )
              "
              @change="handleToggle('sms')"
            >
              <template #label>
                <div>
                  <div class="sub-title">SMSを使う</div>
                  <div class="text mt-2">
                    SMSで送信されるコードで二要素認証を行います。
                  </div>
                </div>
              </template>
            </v-switch>
          </span>
        </template>
        <div class="text-pre-line">
          {{ generateInactiveMessage('二要素認証管理') }}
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

const { COMPANY_FEATURES, isFeatureActive, generateInactiveMessage } =
  useCompanyFeatureComposable();
const { user, updateCurrentUser2Fa } = useUserComposable();
const isOpenDialog = ref(false);
const isSmsAuthEnabled = ref(Boolean(user.tfa_phone_number));
const title = ref('no');
const currentType = ref('');

const handleToggle = (type: 'app' | 'sms' | 'email') => {
  currentType.value = type;
  if (type === 'sms') {
    if (isSmsAuthEnabled.value) {
      title.value = 'SMS認証を有効にする';
      isOpenDialog.value = true;
    } else {
      title.value = 'SMS認証を無効にする';
      isOpenDialog.value = true;
    }
  }
};

const resetToggle = (): void => {
  if (currentType.value === 'sms') {
    isSmsAuthEnabled.value = !isSmsAuthEnabled.value;
  }
  isOpenDialog.value = false;
};

const moveToNext = async (): Promise<void> => {
  router.push({ name: 'twoFactorSetup', params: { mode: currentType.value } });
  isOpenDialog.value = false;
};

const handleConfirmation = (): void => {
  if (currentType.value === 'sms') {
    if (isSmsAuthEnabled.value) {
      moveToNext();
    } else {
      updateCurrentUser2Fa({
        patch: { tfa_phone_number: null },
        noNotification: false,
      });
      isOpenDialog.value = false;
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
