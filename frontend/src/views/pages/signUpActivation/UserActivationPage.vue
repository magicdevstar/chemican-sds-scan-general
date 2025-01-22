<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          {{ $t(m.registrationComplete) }}<br />
          {{ $t(m.pleaseLogin)
          }}<router-link :to="{ name: 'login' }">{{
            $t(m.loginPage)
          }}</router-link
          >{{ $t(m.loginInstruction) }}<br />
          {{ $t(m.redirectMessage) }}
        </v-flex>
      </v-layout>
    </v-container>
  </v-main>
</template>

<script setup lang="ts">
import { defineMessages } from '@/lib/i18n';
import router from '@/router';
import { store } from '@/store/index';
import { dispatchActivateUser } from '@/store/main/actionsMain';
import { commitAddNotification } from '@/store/main/mutations';
import { onMounted } from 'vue';

const m = defineMessages({
  registrationComplete: 'アカウント登録完了しました！',
  pleaseLogin: 'お手数ですが、',
  loginPage: 'ログイン画面',
  loginInstruction: 'より、ログインしてください。',
  redirectMessage: '5秒後に自動的にログイン画面に遷移します。',
  tokenError: '必要なトークンがセットされていません。',
});

const checkToken = () => {
  const token = router.currentRoute.query.token as string;
  if (!token) {
    commitAddNotification(store, {
      messageKey: m.tokenError,
      color: 'error',
    });

    router.push({ name: 'top' });
  } else {
    return token;
  }
};

const submit = async (token: string): Promise<void> => {
  await dispatchActivateUser(store, {
    token: token,
  });
};

onMounted(async (): Promise<void> => {
  const token = checkToken();
  if (token) {
    await submit(token);
    setTimeout(function () {
      router.push({ name: 'login' });
    }, 5 * 1000);
  }
});
</script>
