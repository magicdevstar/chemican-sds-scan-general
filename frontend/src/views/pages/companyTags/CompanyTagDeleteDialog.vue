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
        タグを削除しますか?
      </v-card-title>
      <v-card-text>この操作は取り消すことができません</v-card-text>
      <v-card-actions>
        <v-btn color="error" text @click="handleDeleteClick"> 削除する </v-btn>
        <v-spacer></v-spacer>
        <v-btn color="primary" text @click="closeDialog"> キャンセル </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { CompanyTagFormData, useTagComposable } from '@/composables/useTag';
import { ref, watch } from 'vue';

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
