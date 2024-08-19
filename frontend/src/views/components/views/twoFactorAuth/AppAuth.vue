<template>
  <v-col class="auth-board">
    <v-row class="auth-qr-code">
      <span
        >QRコードをスキャンするか、キーを認証アプリに入力して6桁のコードを取得し、以下に入力してください</span
      >
      <img
        src="/img/sample_qr.svg"
        alt="QR Image"
        width="132px"
        height="136px"
      />
      <div class="qr-code">
        <div class="caption">キー</div>
        <div class="qr-code-copy">
          403FI8570PO23NA33FC
          <v-btn text color="#3D7A64" @click="copyKey">
            <v-icon left>mdi-clipboard-outline</v-icon>
            コピーする
          </v-btn>
        </div>
      </div>
    </v-row>

    <v-row class="auth-code-input">
      <div>認証アプリに表示される6桁のコードを入力してください</div>
      <div class="otp-container">
        <v-otp-input v-model="code" length="6" plain></v-otp-input>
      </div>
    </v-row>

    <v-row class="auth-submit">
      <v-btn color="primary" @click="verifyCode">
        認証アプリを有効にする
      </v-btn>
    </v-row>
  </v-col>
</template>

<script setup lang="ts">
import { ref } from 'vue';

const emits = defineEmits(['submitOtpCode']); // Correct typing of the emitted event

// Reactive state for the authentication code
const code = ref<string>('');

// Function to copy the key
const copyKey = () => {
  navigator.clipboard.writeText('403F1857P023NA33FC').then(() => {
    alert('キーがコピーされました');
  });
};

const verifyCode = () => {
  if (code.value.length !== 6) {
    alert('6桁のコードを入力してください');
    return;
  }
  if (!/^\d{6}$/.test(code.value)) {
    alert('コードは数字のみで構成される必要があります');
    return;
  }
  emits('submitOtpCode', code.value);
  console.log('Entered OTP Code:', code.value);
};
</script>

<style scoped lang="scss">
.auth-board {
  margin-top: 14vh;
  display: flex;
  gap: 6vh;
  flex-direction: column;
  align-items: flex-start;
  padding: 0px;
}

.auth-board > .row,
.auth-board > .row > .col {
  padding: 0px !important;
  margin: 0px !important;
  flex: 0;
}

.auth-qr-code {
  display: flex;
  gap: 5vh;
  flex-direction: column;
  align-items: flex-start;
}

.auth-code-input {
  display: flex;
  gap: 1vh;
  flex-direction: column;
  align-items: flex-start;
}

.auth-submit {
  display: flex;
}

.qr-code-copy {
  font-weight: 700 !important;
  border-bottom: 1px solid #e9e9e9;
  padding-bottom: 6vh;
}

.qr-code-copy > .v-btn {
  font-weight: 700 !important;
}

.otp-container {
  display: flex;
  justify-content: center;
  align-items: center;
  margin-top: 1vh;
}
</style>
