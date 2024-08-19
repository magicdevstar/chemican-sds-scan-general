<template>
  <div class="auth-setup">
    <div class="auth-left">
      <img
        class="top-logo"
        src="/img/logo_white.min.svg"
        alt="ケミカン"
        width="130"
        height="38"
      />

      <v-btn class="back-button" text color="#FFFFFF" @click="goBack">
        <v-icon left>mdi-less-than</v-icon>
        戻る
      </v-btn>

      <div class="text-title display-2">
        <span v-if="type === 'app'">認識アプリを確認してください</span>
        <span v-else-if="type === 'sms'">電話番号を入力してください</span>
        <span v-else-if="type === 'email'"
          >メールアドレスを確認してください</span
        >
        <span v-else-if="type === 'confirm'"
          >リカバリーコードを保存してください</span
        >
      </div>

      <div class="description subtitle-1">
        <span v-if="type === 'sms'"
          >確認コードが記載されたテキストメッセージを受け取ります</span
        >
        <span v-else-if="type === 'email'"
          >確認コードが記載されたメールを受け取ります</span
        >
        <span v-else-if="type === 'confirm'"
          >確認コードが記載されたテキストメッセージを受け取ります</span
        >
      </div>
    </div>

    <div class="auth-right">
      <AppAuth v-if="type === 'app'" @submitOtpCode="moveToRecoveryCode()" />
      <SmsAuth v-else-if="type === 'sms'" @sendCode="moveToRecoveryCode()" />
      <EmailAuth
        v-else-if="type === 'email'"
        @sendVerificationEmailCode="moveToRecoveryCode()"
      />
      <RecoveryCodes v-else-if="type === 'confirm'" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, getCurrentInstance } from 'vue';
import AppAuth from '@/views/components/views/twoFactorAuth/AppAuth.vue';
import SmsAuth from '@/views/components/views/twoFactorAuth/SmsAuth.vue';
import EmailAuth from '@/views/components/views/twoFactorAuth/EmailAuth.vue';
import RecoveryCodes from '@/views/components/views/twoFactorAuth/RecoveryCodes.vue';
import router from '@/router';

const instance = getCurrentInstance();
const route = instance?.proxy.$route;
const type = ref(route?.query.type || 'app');

const goBack = () => {
  router.back();
};

const moveToRecoveryCode = () => {
  type.value = 'confirm';
};
</script>

<style scoped lang="scss">
.auth-setup {
  display: flex;
  height: 100vh;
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
</style>
