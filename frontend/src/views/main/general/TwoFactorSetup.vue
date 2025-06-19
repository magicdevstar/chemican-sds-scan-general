<template>
  <div class="auth-setup">
    <div class="auth-left">
      <img
        class="top-logo"
        :src="logoUrl"
        :alt="$t(sharedMessages.chemican)"
        :width="locale ? 180 : 140"
      />

      <v-btn
        v-if="!confirm"
        class="back-button"
        text
        color="#FFFFFF"
        @click="goBack"
      >
        <v-icon left>mdi-arrow-left</v-icon>
        {{ $t(sharedMessages.back) }}
      </v-btn>

      <div class="text-title display-2">
        <span v-if="mode === 'totp' && !confirm">{{ $t(m.checkAuthApp) }}</span>
        <span v-else-if="mode === 'totp' && confirm">{{
          $t(m.saveRecoveryCode)
        }}</span>
        <span v-else-if="mode === 'phone_code' && !confirm">{{
          $t(m.enterPhoneNumber)
        }}</span>
      </div>

      <div class="description subtitle-1">
        <span v-if="mode === 'phone_code'">
          {{ $t(m.receiveCodeText) }}
        </span>
        <span v-else-if="mode === 'email'">
          {{ $t(m.receiveCodeEmail) }}
        </span>
        <span v-if="mode === 'totp' && !confirm">
          {{ $t(m.totpDescription) }}
          <ul class="app-list">
            <li>{{ $t(m.googleAuthenticatorApp) }}</li>
            <li>{{ $t(m.microsoftAuthenticatorApp) }}</li>
          </ul>
        </span>
      </div>
    </div>

    <div class="auth-right">
      <SmsAuth v-if="mode === 'phone_code'" @sendCode="moveToRecoveryCode()" />
      <TotpAuth v-if="mode === 'totp'" @sendCode="moveToRecoveryCode()" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';
import SmsAuth from '@/views/components/views/twoFactorAuth/SmsAuth.vue';
import TotpAuth from '@/views/components/views/twoFactorAuth/TotpAuth.vue';
import router from '@/router';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { store } from '@/store/index';
import { readUserLocale } from '@/store/main/getters';

const locale = computed(() => readUserLocale(store));
const logoUrl = computed(() => {
  return readUserLocale(store) === 'ja-JP'
    ? '/img/top/logo_white.min.svg'
    : '/img/top/logo_white.en.min.svg';
});

const m = defineMessages({
  checkAuthApp: '認証アプリに表示されるコードを入力してください',
  enterPhoneNumber: '電話番号を入力してください',
  saveRecoveryCode: 'リカバリーコードを保存してください',
  receiveCodeText: '確認コードが記載されたテキストメッセージを受け取ります',
  receiveCodeEmail: '確認コードが記載されたメールを受け取ります',
  totpDescription:
    '二要素認証のパスコードを確認するために、スマートフォンに認証アプリをインストールしてください。ケミカンでは、タイムベース・ワンタイムパスワード（TOTP）方式に対応した、以下のような認証アプリをご利用いただけます：',
  googleAuthenticatorApp: 'Google Authenticator（iPhone / Android）',
  microsoftAuthenticatorApp: 'Microsoft Authenticator（iPhone / Android）',
});

defineProps<{
  mode: 'totp' | 'phone_code' | 'email';
}>();

const confirm = ref(false);

const goBack = () => {
  router.back();
};

const moveToRecoveryCode = () => {
  confirm.value = true;
};
</script>

<style scoped lang="scss">
.auth-setup {
  display: flex;
  min-height: 100vh;
  font-family: Arial, sans-serif;
}

.auth-left {
  flex: 6;
  background-color: #0f8277;
  color: white;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  padding: 0vw 10vw;
  position: relative;
}

.auth-right {
  flex: 10;
  display: flex;
  padding: 0vw 15vw 0 10vw;
  font-family: Roboto, sans-serif !important;
}

.top-logo {
  position: flex;
  margin-top: 4vh;
}

.back-button {
  position: flex;
  margin-top: 2vh;
  padding: 0 !important;
}

.text-title {
  position: flex;
  margin-top: 9vh;
  font-weight: 600;
  line-height: 53px;
}

.description {
  position: flex;
  margin-top: 2vh;
  font-weight: 400;
  font-size: 18px;
  line-height: 26px;
  font-family: Roboto, sans-serif;
}

.app-list {
  margin-top: 0.5rem;
  padding-left: 20px;
}

.app-list li {
  list-style-type: disc;
}
</style>
