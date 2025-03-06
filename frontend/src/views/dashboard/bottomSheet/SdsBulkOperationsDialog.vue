<template>
  <v-dialog
    v-model="model"
    width="500"
    @keydown.esc="closeDialog"
    @click:outside="closeDialog"
  >
    <BaseFormCard :header="$t(m.bulkEditWithCsv)">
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
                <v-btn
                  outlined
                  data-cy="add-file-button"
                  style="background-color: rgb(238, 238, 238)"
                >
                  {{ $t(m.uploadCsvFile) }}
                </v-btn>
              </div>
            </v-card>
            <v-card-text>
              <a
                href="#"
                style="text-decoration: none"
                @click.prevent="handleDownloadClick"
                data-cy="download-csv-link"
                >{{ $t(m.downloadCsvFile) }}</a
              >
            </v-card-text>
          </v-row>
        </v-container>
      </template>
      <template #action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn
            color="cancel"
            text
            @click="handleCancelClick"
            data-cy="cancel-button"
          >
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-btn
            color="primary"
            text
            @click="handleExecuteClick"
            data-cy="execute-button"
            :disabled="!disableExecutButton"
          >
            {{ $t(sharedMessages.execute) }}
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
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  bulkEditWithCsv: 'CSVファイルでの一括編集',
  uploadCsvFile: 'ファイルを追加',
  downloadCsvFile: '選択中のSDSから一括編集用のCSVファイルをダウンロードする',
});

const props = defineProps<{
  value: boolean;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'downloadCSV'): void;
  (e: 'uploadCSV', file: File, hideParentModal: boolean): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const disableExecutButton = ref<boolean>(false);
const fileInputRef = ref<HTMLInputElement | null>(null);
const csvFile = ref<File | null>(null);

const closeDialog = () => {
  model.value = false;
};

const handleCancelClick = () => {
  closeDialog();
};

const handleDownloadClick = () => {
  emit('downloadCSV');
};

const handleExecuteClick = () => {
  if (csvFile.value) {
    emit('uploadCSV', csvFile.value, true);
  } else {
    commitAddNotification(store, {
      messageKey: 'No file selected!',
      color: 'error',
    });
  }
};

const triggerFileInput = () => {
  if (fileInputRef.value) {
    fileInputRef.value.click();
  } else {
    commitAddNotification(store, {
      messageKey: 'CSVファイル以外アップロード不可にする。',
      color: 'error',
    });
  }
};

const handleFileUpload = (e: Event | DragEvent) => {
  const target = e.target as HTMLInputElement;
  if (e instanceof DragEvent && e.dataTransfer?.files.length) {
    csvFile.value = e.dataTransfer.files[0];
  } else if (target.files && target.files.length > 0) {
    csvFile.value = target.files[0];
  }

  // Check if file exists and validate file type
  if (csvFile.value) {
    if (!csvFile.value.name.toLowerCase().endsWith('.csv')) {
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
    disableExecutButton.value = true;
    emit('uploadCSV', csvFile.value, true);
  }
};
</script>
