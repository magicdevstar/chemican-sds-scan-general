<template>
  <v-dialog
    v-model="localValue"
    width="500"
    :retain-focus="false"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <v-card>
      <v-card-title class="text-h5 lighten-2">
        {{ $t(m.confirmDeleteTag) }}
      </v-card-title>
      <v-card-text>{{ $t(sharedMessages.operationIrreversible) }}</v-card-text>
      <v-card-actions>
        <v-btn color="error" text @click="handleDeleteClick">
          {{ $t(sharedMessages.deleteAction) }}
        </v-btn>
        <v-spacer></v-spacer>
        <v-btn color="primary" text @click="closeDialog">
          {{ $t(sharedMessages.cancel) }}</v-btn
        >
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { CompanyTagFormData, useTagComposable } from '@/composables/useTag';
import { ref, watch } from 'vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  confirmDeleteTag: 'タグを削除しますか?',
});

const props = defineProps<{
  value: boolean; // Dialog open/close
  selectedTag?: CompanyTagFormData;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'deleted'): void;
}>();

// for Dialog control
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

const { deleteCompanyTag } = useTagComposable();
const handleDeleteClick = async () => {
  if (!props.selectedTag?.id) {
    return;
  }
  await deleteCompanyTag(props.selectedTag?.id);
  emit('deleted');
  closeDialog();
};
</script>

<style scoped lang="scss"></style>
