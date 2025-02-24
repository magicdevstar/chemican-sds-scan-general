<template>
  <v-dialog
    v-model="model"
    width="500"
    @keydown.esc="closeDialog"
    @click:outside="closeDialog"
  >
    <BaseFormCard :header="`CSVファイルでの一括編集`">
      <template #content>
        <v-container>
          <v-row align="center" justify="center">
            <v-card
              class="my-6"
              outlined
              width="90%"
              style="
                border: dashed 1px rgba(0, 0, 0, 0.37);
                border-radius: 10px;
                cursor: pointer;
              "
              @dragover.prevent
              @drop.prevent="handleFileUpload"
              @click.stop="triggerFileInput"
            >
              <input
                ref="fileInputRef"
                type="file"
                style="display: none"
                accept=".csv"
                data-cy="file-input"
                @change="handleFileUpload"
              />
              <div class="text-center my-10">
                <v-btn color="#EEE">ファイルを追加</v-btn>
              </div>
            </v-card>
            <v-card-text>
              <a
                href="#"
                style="text-decoration: none"
                @click="handleDownloadClick"
                >選択中のSDSから一括編集用のCSVファイルをダウンロードする</a
              >
            </v-card-text>
          </v-row>
        </v-container>
      </template>
      <template #action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <template>
            <v-btn color="cancel" text @click="handleCancelClick"
              >キャンセル</v-btn
            >
            <v-btn color="primary" text @click="handleExecuteClick"
              >実行する</v-btn
            >
          </template>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { computed, ref } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { commitAddNotification } from '@/store/main/mutations';
import { store } from '@/store/index';

const props = defineProps<{
  value: boolean;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'downloadCSV'): void;
  (e: 'uploadCSV', file: any): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const closeDialog = () => {
  model.value = false;
};

const handleExecuteClick = () => {
  closeDialog();
};

const handleCancelClick = () => {
  closeDialog();
};

const handleDownloadClick = () => {
  emit('downloadCSV');
};

const fileInputRef = ref(null);

const triggerFileInput = () => {
  if (fileInputRef.value) {
    fileInputRef.value.click();
  } else {
    console.error('File input is not available');
  }
};

const handleFileUpload = (e: Event) => {
  let file: File | null = null;
  
  // Handle DragEvent
  if (e instanceof DragEvent && e.dataTransfer?.files.length) {
    file = e.dataTransfer.files[0];
  }
  // Handle Input event for file input
  else if (e.target && (e.target as HTMLInputElement).files?.length) {
    file = (e.target as HTMLInputElement).files[0];
  }

  // Check if file exists and validate file type
  if (file) {
    if (!file.name.toLowerCase().endsWith('.csv')) {
      commitAddNotification(store, {
        messageKey: 'CSVファイル以外アップロード不可にする。',
        color: 'error',
      });

      // Clear the input if it's from file input
      if (fileInputRef.value) {
        fileInputRef.value.value = '';
      }
      return;
    }
    closeDialog();
    emit('uploadCSV', file);
  }
};
</script>
