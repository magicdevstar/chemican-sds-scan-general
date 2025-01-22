<template>
  <v-dialog
    v-model="model"
    width="500"
    @keydown.esc="closeDialog"
    @click:outside="closeDialog"
  >
    <BaseFormCard
      :header="$t(m.deleteConfirmation, { count: selectedSdsCount })"
    >
      <template #content>
        <v-card-text class="mt-2">
          {{ $t(m.executionWarning) }}
        </v-card-text>
      </template>
      <template #action>
        <BaseCardAction
          is-deletable
          valid
          @delete="handleDeleteClick"
          @deactivate="handleCancelClick"
        />
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { computed } from 'vue';
import BaseCardAction from '@/views/base/BaseCardAction.vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { defineMessages } from '@/lib/i18n';

const m = defineMessages({
  deleteConfirmation: '選択した{count}件を削除しますか?',
  executionWarning:
    '「実行する」をクリックすると、選択されたSDSファイルが削除されます。操作は取り消すことはできません。',
});

const props = defineProps<{
  value: boolean;
  selectedSdsCount: number;
}>();
const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'delete'): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const closeDialog = () => {
  model.value = false;
};

const handleDeleteClick = () => {
  emit('delete');
  closeDialog();
};

const handleCancelClick = () => {
  closeDialog();
};
</script>
