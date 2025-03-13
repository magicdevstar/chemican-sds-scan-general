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
import { commitAddNotification } from '@/store/main/mutations';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import ResetPasswordForm from '@/views/pages/resetPassword/ResetPasswordForm.vue';
import { onMounted, ref } from 'vue';
import { checkToken } from '@/plugins/jwt-decode';
import { defineMessages } from '@/lib/i18n';

const m = defineMessages({
  changePassword: 'パスワードを変更',
  invalidToken:
    'パスワードリセットリンクが無効または期限切れです。再度パスワード再発行の手続きを行ってください。',
  passwordResetFailed:
    'パスワードのリセットに失敗しました。もう一度お試しいただくか、サポートにお問い合わせください。',
});

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const password = ref<string>('');
const passwordConfirmation = ref<string>('');

const validateToken = async (): Promise<string | null> => {
  const token = router.currentRoute.query.token as string;
  const result = await checkToken(token, store);
  if (!result.isValid) {
    commitAddNotification(store, {
      messageKey: m.invalidToken,
      color: 'error',
    });
    router.replace({ name: 'passwordRecovery' });
    return null;
  }
  return result.token;
};

const submit = async (): Promise<void> => {
  if (!isValidForm.value) {
    return;
  }

  isLoading.value = true;
  try {
    const passwordResetToken = await validateToken();
    if (!passwordResetToken) {
      return;
    }

    await dispatchResetPassword(store, {
      passwordResetToken,
      password: password.value,
    });
  } catch (e) {
    console.error(e);
    commitAddNotification(store, {
      messageKey: m.passwordResetFailed,
      color: 'error',
    });
  } finally {
    isLoading.value = false;
  }
};

onMounted(async () => {
  await validateToken();
});
</script>
