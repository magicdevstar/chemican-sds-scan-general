<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <v-alert v-if="messageText" :type="messageType" dismissible>
            {{ messageText }}
          </v-alert>
          <BaseFormCard header="ログイン">
            <template #content>
              <v-card-text>
                <LoginForm
                  :email.sync="email"
                  :password.sync="password"
                  @update:isValidForm="isValidForm = $event"
                />
              </v-card-text>
            </template>
            <template #action>
              <v-card-actions>
                <BaseButtonSubmit
                  class="px-2"
                  text="ログイン"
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
                  text="パスワードを忘れた方はこちら"
                  @click="$router.push({ name: 'passwordRecovery' })"
                />
              </v-card-actions>
            </template>
          </BaseFormCard>
          <div class="font-weight-bold text-center my-4">
            アカウントをお持ちでない方は
          </div>
          <BaseButtonSubmit
            class="px-2"
            text="新規登録(無料)"
            @click="$router.push({ name: 'signUp' })"
          />
        </v-flex>
      </v-layout>
    </v-container>
  </v-main>
</template>

<script setup lang="ts">
import { store } from '@/store/index';
import { ref } from 'vue';

import { dispatchLogIn } from '@/store/main/actionsMain';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import BaseButtonText from '@/views/base/BaseButtonText.vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import LoginForm from '@/views/pages/login/LoginForm.vue';

defineProps<{ messageText: string; messageType: string }>();

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const email = ref<string>('');
const password = ref<string>('');

const submit = async (): Promise<void> => {
  isLoading.value = true;

  try {
    const data = {
      username: email.value,
      password: password.value,
    };

    await dispatchLogIn(store, data);
  } catch (e) {
    console.log(e);
  } finally {
    isLoading.value = false;
  }
};
</script>

<style></style>
