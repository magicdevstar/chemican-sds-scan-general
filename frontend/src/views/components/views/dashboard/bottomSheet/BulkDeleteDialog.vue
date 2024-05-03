<template>
  <v-dialog v-model="model" width="500" @click:outside="closeDialog" keydown.esc="closeDialog">
    <BaseFormCard :header="`選択した${selectedSdsCount}件を削除しますか?`">
      <template v-slot:content>
        <v-card-text class="mt-2">
          「実行する」をクリックすると、選択されたSDSファイルが削除されます。操作は取り消すことはできません。
        </v-card-text>
      </template>
      <template v-slot:action>
        <BaseCardAction
          isDeletable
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
import BaseCardAction from '@/views/components/base/BaseCardAction.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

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
  set: value => emit('input', value),
})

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
