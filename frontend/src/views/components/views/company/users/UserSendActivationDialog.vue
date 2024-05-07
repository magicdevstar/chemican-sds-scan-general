<template>
  <v-dialog
    v-model="value"
    width="500"
    :retain-focus="false"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <BaseFormCard header="アカウント登録完了用メールを再送信しますか？">
      <template v-slot:content>
        <v-card-text class="mt-4">
          「送信する」をクリックすると、以下のメールアドレスにアカウント登録完了用のメールが送信されます。<br />
          <br />
          氏名:
          {{ `${user.last_name} ${user.middle_name} ${user.first_name}`
          }}<br />
          Email: {{ user.email }}<br />
          <br />
          ※ 送信後は24時間以内にアカウント登録完了を完了してください。<br />
        </v-card-text>
      </template>
      <template v-slot:action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDialog">
            キャンセル
          </v-btn>
          <v-btn color="primary" text @click="handleSendActivationClick">
            送信する
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>

<script setup lang="ts">
import { computed } from 'vue';
import { User } from '@/interfaces/vuex/user';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';

const props = defineProps<{
  value: boolean;
  user?: User;
}>();
const emits = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'send', value: string): void;
}>();

const model = computed({
  get: () => props.value,
  set: value => emits('input', value),
})

const closeDialog = () => {
  model.value = false;
};

const handleSendActivationClick = async () => {
  if (!props.user) {
    throw new Error('User is required');
  }
  emits('send', props.user.email);
  closeDialog();
};
</script>

<style scoped lang="scss">
</style>
