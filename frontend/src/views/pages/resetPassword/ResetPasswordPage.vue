<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <BaseFormCard :header="$t(m.changePassword)">
            <template #content>
              <v-card-text>
                <ResetPasswordForm
                  :password.sync="password"
                  :password-comfirmation.sync="passwordConfirmation"
                  @update:isValidForm="isValidForm = $event"
                />
              </v-card-text>
            </template>
            <template #action>
              <v-card-actions>
                <BaseButtonSubmit
                  class="px-2 mb-2"
                  :text="$t(m.changePassword)"
                  :disabled="!isValidForm"
                  :is-loading="isLoading"
                  @click="submit"
                />
              </v-card-actions>
            </template>
          </BaseFormCard>
        </v-flex>
      </v-layout>
    </v-container>
  </v-main>
</template>

<script setup lang="ts">
import router from '@/router';
import { store } from '@/store/index';
import { dispatchResetPassword } from '@/store/main/actionsMain';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import ResetPasswordForm from '@/views/pages/resetPassword/ResetPasswordForm.vue';
import { onMounted, ref } from 'vue';
import { checkToken } from '@/plugins/jwt-decode';
import { defineMessages } from '@/lib/i18n';

const m = defineMessages({
  changePassword: 'パスワードを変更',
});

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const password = ref<string>('');
const passwordConfirmation = ref<string>('');

const validateToken = () => {
  const token = router.currentRoute.query.token as string;
  const result = checkToken(token, store, router);
  return result.token;
};

const submit = async (): Promise<void> => {
  if (isValidForm.value) {
    const token = validateToken();
    if (token) {
      await dispatchResetPassword(store, {
        token,
        password: password.value,
      });

      router.push({ name: 'top' });
    }
  }
};

onMounted(() => {
  validateToken();
});
</script>
