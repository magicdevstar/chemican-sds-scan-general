<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <v-alert
            v-if="!messageKey && !messageType && comingFromLogout"
            type="success"
          >
            {{ $t(m.logoutSuccessful) }}
          </v-alert>
          <v-alert v-if="messageKey" :type="messageType">
            {{ $t(messageKey) }}
          </v-alert>
          <v-alert v-if="messageText" :type="messageType">
            {{ messageText }}
          </v-alert>
          <BaseFormCard :header="$t(sharedMessages.login)">
            <template #content>
              <v-card-text>
                <LoginForm
                  :email.sync="email"
                  :password.sync="password"
                  @update:isValidForm="isValidForm = $event"
                  @submit="submit"
                />
              </v-card-text>
            </template>
            <template #action>
              <v-card-actions>
                <BaseButtonSubmit
                  class="px-2"
                  :text="$t(sharedMessages.login)"
                  :disabled="!isValidForm"
                  :is-loading="isLoading"
                  data-cy="login-button"
                  @click="submit"
                />
              </v-card-actions>
              <v-card-actions>
                <BaseButtonText
                  class="mt-2"
                  color="primary"
                  :text="$t(m.forgotPassword)"
                  @click="$router.push({ name: 'passwordRecovery' })"
                />
              </v-card-actions>
            </template>
          </BaseFormCard>
          <div class="font-weight-bold text-center my-4">
            {{ $t(m.noAccount) }}
          </div>
          <a :href="signupUrl" class="px-2">
            <BaseButtonSubmit :text="$t(m.signUpFree)" />
          </a>
        </v-flex>
      </v-layout>
    </v-container>
  </v-main>
</template>

<script setup lang="ts">
import { store } from '@/store/index';
import { ref, computed } from 'vue';

import { dispatchLogIn } from '@/store/main/actionsMain';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import BaseButtonText from '@/views/base/BaseButtonText.vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import LoginForm from '@/views/pages/login/LoginForm.vue';
import router from '@/router';

import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  forgotPassword: 'パスワードを忘れた方はこちら',
  noAccount: 'アカウントをお持ちでない方は',
  signUpFree: '新規登録(無料)',
  logoutSuccessful: 'ログアウトしました',
});

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const email = ref<string>('');
const password = ref<string>('');
const messageKey = ref<string>('');
const messageText = ref<string>('');
const messageType = ref<string>('');
const chemicanUrl = process.env.VUE_APP_CHEMICAN_URL || '/#';

const signupUrl = computed(() => {
  return `${chemicanUrl}/signup`;
});

const comingFromLogout = computed(() => {
  const query = router.history.current.query;
  return query && query.logout === 'true';
});

const submit = async (): Promise<void> => {
  isLoading.value = true;

  messageKey.value = '';
  messageText.value = '';
  messageType.value = '';

  try {
    const data = {
      username: email.value,
      password: password.value,
    };

    const res = await dispatchLogIn(store, data);
    if (res && res.error) {
      messageText.value = res.messageText;
      messageKey.value = res.messageKey;
      messageType.value = 'error';
    }
  } catch (e) {
    console.log(e);
    messageText.value = sharedMessages.genericError;
    messageType.value = 'error';
  } finally {
    isLoading.value = false;
  }
};
</script>

<style></style>
