<template>
  <v-dialog
    v-model="localValue"
    width="500"
    :retain-focus="false"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <BaseFormCard :header="$t(m.resendConfirmationEmail)">
      <template #content>
        <v-card-text class="mt-4">
          {{ $t(m.sendEmailPrompt) }}<br />
          <br />
          {{ $t(sharedMessages.fullName) }}:
          {{ `${user.last_name} ${user.middle_name} ${user.first_name}` }}<br />
          {{ $t(sharedMessages.email) }}: {{ user.email }}<br />
          <br />
          {{ $t(m.completeRegistrationNote) }}<br />
        </v-card-text>
      </template>
      <template #action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDialog">
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-btn color="primary" text @click="handleSendActivationClick">
            {{ $t(m.send) }}
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue';
import { User } from '@/interfaces/vuex/user';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  resendConfirmationEmail: 'アカウント登録完了用メールを再送信しますか？',
  sendEmailPrompt:
    '「送信する」をクリックすると、以下のメールアドレスにアカウント登録完了用のメールが送信されます。',
  completeRegistrationNote:
    '※ 送信後は24時間以内にアカウント登録完了を完了してください。',
  send: '送信する',
});

const props = defineProps<{
  value: boolean;
  user?: User;
}>();
const emits = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'send', value: string): void;
}>();

const localValue = ref(props.value);

watch(
  () => props.value,
  (newValue) => {
    localValue.value = newValue;
  }
);

const closeDialog = () => {
  emits('input', false);
};

const handleSendActivationClick = async () => {
  if (!props.user) {
    throw new Error('User is required');
  }
  emits('send', props.user.email);
  closeDialog();
};
</script>

<style scoped lang="scss"></style>
