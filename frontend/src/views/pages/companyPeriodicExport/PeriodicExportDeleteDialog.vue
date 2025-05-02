<template>
  <v-dialog
    v-model="localValue"
    width="500"
    :retain-focus="false"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <BaseFormCard :header="$tc(m.deletePeriodicExportSetting)">
      <template #content>
        <v-card-text class="mt-4">
          {{ $t(sharedMessages.name) }}: {{ props.exportSetting?.name }}<br />
          {{ $t(sharedMessages.operationIrreversible) }}
        </v-card-text>
      </template>
      <template #action>
        <v-card-actions>
          <v-btn color="error" text @click="handleDeleteClick">
            {{ $t(sharedMessages.deleteAction) }}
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
import { onMounted, ref, watch } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import sharedMessages from '@/lib/shared-messages';
import { defineMessages } from '@/lib/i18n';
import { GetCompanyPeriodicExportSetting } from '@/interfaces/api/general/company';

const m = defineMessages({
  deletePeriodicExportSetting: '定期エクスポートを削除しますか？',
});

const props = defineProps<{
  value: boolean;
  exportSetting: GetCompanyPeriodicExportSetting | undefined;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (
    e: 'delete',
    exportSetting: GetCompanyPeriodicExportSetting | undefined
  ): void;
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
  emit('delete', props.exportSetting);
  closeDialog();
};

onMounted(() => {
  if (!props.exportSetting) {
    closeDialog();
  }
});
</script>
