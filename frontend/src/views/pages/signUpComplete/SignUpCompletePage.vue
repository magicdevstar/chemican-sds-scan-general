<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-center">
            <div class="text-h4 my-2">{{ $t(m.emailSentTitle) }}</div>
            <div class="mt-8">
              <p>
                {{ $t(m.emailSentMessage1) }}
              </p>
              <p>
                {{ $t(m.emailSentMessage2) }}
              </p>
            </div>
          </div>
        </v-flex>
      </v-layout>
    </v-container>
  </v-main>
</template>

<script>
import { defineMessages } from '@/lib/i18n';

const m = defineMessages({
  emailSentTitle: '登録用メールが送信されました',
  emailSentMessage1:
    '入力されたメールアドレスにアカウント登録完了用のメールを送信しました。',
  emailSentMessage2:
    'メールボックスをご確認いただき、24時間以内にメール本文のリンクにアクセスしてアカウント登録完了をお願いいたします。',
});

export default {
  name: 'EmailSent',
  m,
};
</script>
