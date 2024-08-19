<template>
  <v-row>
    <v-col cols="12">
      <div class="title text-left mt-8">二要素認証を設定する</div>
      <div class="text mt-4">
        パスワードと認証コードの両方で確認を行うことで、セキュリティを強化します。
      </div>
    </v-col>

    <v-col cols="12">
      <v-row align="center">
        <v-col cols="12">
          <v-switch
            v-model="isAppAuthEnabled"
            inset
            @change="handleToggle('app')"
          >
            <template #label>
              <div>
                <div class="sub-title">
                  認証アプリを使う
                  <v-chip class="sub-tag ma-1" color="#D3F0E6" label small
                    >推奨</v-chip
                  >
                </div>
                <div class="text">
                  Google AuthenticatorやMicrosoft
                  Authenticatorなどの認証アプリを使って二要素認証を行います。
                </div>
              </div>
            </template>
          </v-switch>
        </v-col>
      </v-row>

      <v-divider />

      <v-row align="center">
        <v-col cols="12">
          <v-switch
            v-model="isSmsAuthEnabled"
            inset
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
        </v-col>
      </v-row>
      <v-divider />

      <v-row align="center">
        <v-col cols="12">
          <v-switch
            v-model="isEmailAuthEnabled"
            inset
            @change="handleToggle('email')"
          >
            <template #label>
              <div>
                <div class="sub-title">メールアドレスを使う</div>
                <div class="text mt-2">
                  メールに送信されるコードで二要素認証を行います。
                </div>
              </div>
            </template>
          </v-switch>
        </v-col>
      </v-row>

      <v-divider />
    </v-col>
    <ConfirmDialog
      :is-open="isOpenDialog"
      :title-text="title"
      @closeDialog="resetToggle"
      @openDialog="moveToNext"
    />
  </v-row>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import ConfirmDialog from './ConfirmDialog.vue';
import router from '@/router';

const isOpenDialog = ref(false);
const isAppAuthEnabled = ref(false);
const isSmsAuthEnabled = ref(false);
const isEmailAuthEnabled = ref(false);
const title = ref('no');
const currentType = ref('');

const handleToggle = (type: 'app' | 'sms' | 'email') => {
  currentType.value = type;
  if (type === 'app' && isAppAuthEnabled.value) {
    title.value = '認証アプリを有効にする';
    isOpenDialog.value = true;
  } else if (type === 'sms' && isSmsAuthEnabled.value) {
    title.value = 'SMS認証を有効にする';
    isOpenDialog.value = true;
  } else if (type === 'email' && isEmailAuthEnabled.value) {
    title.value = 'メール認証を有効にする';
    isOpenDialog.value = true;
  }
};

const resetToggle = (): void => {
  if (currentType.value === 'app') {
    isAppAuthEnabled.value = false;
  } else if (currentType.value === 'sms') {
    isSmsAuthEnabled.value = false;
  } else if (currentType.value === 'email') {
    isEmailAuthEnabled.value = false;
  }
  isOpenDialog.value = false;
};

const moveToNext = (): void => {
  router.push({ name: 'twoFactorSetup', query: { type: currentType.value } });
  isOpenDialog.value = false;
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
