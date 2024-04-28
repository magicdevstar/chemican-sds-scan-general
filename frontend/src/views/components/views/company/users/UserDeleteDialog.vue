<template>
  <v-dialog v-model="value" width="500" :retain-focus="false" @click:outside="closeDialog">
    <v-card>
      <v-card-title class="text-h5 lighten-2">
        ユーザーを削除しますか？
      </v-card-title>

      <v-card-text> この操作は取り消すことができません </v-card-text>

      <v-divider></v-divider>

      <v-card-actions>
        <v-btn color="error" text @click="handleDeleteClick">
          削除する
        </v-btn>
        <v-spacer></v-spacer>
        <v-btn color="primary" text @click="closeDialog">
          キャンセル
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { User } from '@/interfaces/vuex/user';
import { computed } from 'vue';

const props = defineProps<{
  value: boolean;
  user?: User;
}>();
const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'delete', email: string): void;
}>();

const model = computed({
  get: () => props.value,
  set: value => emit('input', value),
})

const closeDialog = () => {
  model.value = false;
};

const handleDeleteClick = async () => {
  if (!props.user) {
    throw new Error('User is required');
  }
  emit('delete', props.user.email);
  closeDialog();
};
</script>

<style scoped lang="scss">

</style>
