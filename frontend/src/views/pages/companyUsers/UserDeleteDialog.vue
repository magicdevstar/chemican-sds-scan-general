<template>
  <v-dialog
    v-model="localValue"
    width="500"
    :retain-focus="false"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <BaseFormCard :header="$t(sharedMessages.deleteActionUser)">
      <template #content>
        <v-card-text class="mt-4">
          {{ $t(sharedMessages.operationIrreversible) }}
        </v-card-text>
      </template>
      <template #action>
        <v-card-actions>
          <v-btn color="error" text @click="handleDeleteClick">
            {{ $t(sharedMessages.deleteActionAction) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="primary" text @click="closeDialog">
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>

<script setup lang="ts">
import { User } from '@/interfaces/vuex/user';
import { ref, watch } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import sharedMessages from '@/lib/shared-messages';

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
