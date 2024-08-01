<template>
  <v-dialog
    v-model="localValue"
    width="500"
    :retain-focus="false"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <BaseFormCard header="ユーザーを削除しますか？">
      <template #content>
        <v-card-text class="mt-4">
          この操作は取り消すことができません
        </v-card-text>
      </template>
      <template #action>
        <v-card-actions>
          <v-btn color="error" text @click="handleDeleteClick">
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="primary" text @click="closeDialog"> キャンセル </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>

<script setup lang="ts">
import { User } from '@/interfaces/vuex/user';
import { ref, watch } from 'vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';

const props = defineProps<{
  value: boolean;
  user?: User;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'delete', email: string): void;
}>();

const localValue = ref(props.value);

watch(
  () => props.value,
  (newValue) => {
    localValue.value = newValue;
  }
);

const closeDialog = () => {
  emit('input', false);
};

const handleDeleteClick = async () => {
  if (!props.user) {
    throw new Error('User is required');
  }
  emit('delete', props.user.email);
  closeDialog();
};
</script>

<style scoped lang="scss"></style>
