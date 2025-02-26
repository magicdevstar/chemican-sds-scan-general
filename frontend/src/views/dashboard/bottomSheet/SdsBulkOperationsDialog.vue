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
              data-cy="csv-upload-area"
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
                <v-btn text data-cy="add-file-button" 
                  style="border: 1px rgb(238, 238, 238) solid;
                  background-color: rgb(238, 238, 238);"
                >
                  ファイルを追加
                </v-btn>
              </div>
            </v-card>
            <v-card-text>
              <a
                href="#"
                style="text-decoration: none"
                @click.prevent="handleDownloadClick"
                data-cy="download-csv-link"
              >選択中のSDSから一括編集用のCSVファイルをダウンロードする</a>
            </v-card-text>
          </v-row>
        </v-container>
      </template>
      <template #action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="handleCancelClick" data-cy="cancel-button">
            キャンセル
          </v-btn>
          <v-btn color="primary" text @click="handleExecuteClick" data-cy="execute-button">
            実行する
          </v-btn>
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
  (e: 'uploadCSV', file: File): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const fileInputRef = ref<HTMLInputElement | null>(null);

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
    emit('uploadCSV', file);
  }
};
</script>