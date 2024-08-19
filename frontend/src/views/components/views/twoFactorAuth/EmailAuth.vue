<template>
  <v-col class="email-auth-board">
    <v-row class="email-verification-input">
      <label for="email-address" class="label">メールアドレス</label>
      <div class="email-input-group">
        <v-text-field
          id="email-address"
          v-model="emailAddress"
          class="email-input"
          placeholder="メールアドレスを入力してください"
          type="email"
          hide-details="auto"
          :error="emailError"
          :error-messages="
            emailError ? '有効なメールアドレスを入力してください。' : ''
          "
        ></v-text-field>
      </div>
      <p class="disclaimer">
        確認コードを受け取るために、メールアドレスを入力してください
      </p>
    </v-row>

    <v-row class="auth-submit">
      <v-btn color="primary" @click="sendVerificationEmail">
        メールアドレスを送信する
      </v-btn>
    </v-row>
  </v-col>
</template>

<script setup lang="ts">
import { ref } from 'vue';

// State for the email address input
const emailAddress = ref('');
const emailError = ref(false);

// Define emits for sending events
const emits = defineEmits(['sendVerificationEmailCode']);

// Function to handle sending the verification email
const sendVerificationEmail = (): void => {
  if (validateEmail(emailAddress.value)) {
    emailError.value = false;
    emits('sendVerificationEmailCode', emailAddress.value);
  } else {
    emailError.value = true;
  }
};

// Email validation function
const validateEmail = (email: string): boolean => {
  const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return re.test(email);
};
</script>

<style scoped lang="scss">
.email-auth-board {
  margin-top: 14vh;
  display: flex;
  flex-direction: column;
  gap: 3vh;
}

.email-verification-input {
  display: flex;
  flex-direction: column;
  gap: 1vh;
}

.email-input-group {
  display: flex;
  align-items: center;
  gap: 10px;
}

.email-input {
  width: 358px;
  background-color: rgba(0, 0, 0, 0.06);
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

.email-auth-board > .row,
.email-auth-board > .row > .col {
  padding: 0px !important;
  margin: 0px !important;
  flex: 0;
}
</style>
