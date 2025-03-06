<template>
  <v-dialog
    v-model="model"
    width="500"
    @keydown.esc="closeDialog"
    @click:outside="closeDialog"
  >
    <BaseFormCard :header="$t(m.pdfDownloadModalHeader)">
      <template #content>
        <v-card-text class="mt-2">
          {{ $t(m.pdfDownloadModalBody) }}
        </v-card-text>
      </template>
      <template #action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <template>
            <v-btn color="cancel" text @click="handleCancelClick"
              >{{ $t(m.pdfDownloadCancel) }}</v-btn
            >
            <v-btn color="primary" text @click="handleExecuteClick"
              >{{ $t(m.pdfDownloadExecute) }}</v-btn
            >
          </template>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { computed } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { defineMessages } from '@/lib/i18n';

const m = defineMessages({
  pdfDownloadModalHeader: '選択中のSDSをダウンロードしますか？',
  pdfDownloadModalBody: '「実行する」をクリックすると、ご自身のメールアドレスにファイルダウンロードURLが記載されたメールが送信されます。',
  pdfDownloadExecute: '実行する',
  pdfDownloadCancel:'キャンセル'
});

const props = defineProps<{
  value: boolean;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'download'): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const closeDialog = () => {
  model.value = false;
};

const handleExecuteClick = () => {
  emit('download');
  closeDialog();
};

const handleCancelClick = () => {
  closeDialog();
};
</script>
