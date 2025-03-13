<template>
  <v-dialog v-model="model" width="500" persistent>
    <BaseFormCard :header="$t(sharedMessages.bulkEditWithCsv)">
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
              data-cy="csv-upload-area"
              @dragover.prevent
              @drop.prevent="handleFileUpload"
              @click.stop="triggerFileInput"
            >
              <div>
                <input
                  ref="fileInputRef"
                  type="file"
                  style="display: none"
                  accept=".csv"
                  data-cy="file-input"
                  @change="handleFileUpload"
                />
                <div v-if="!isDownloadable" class="text-center my-10">
                  <v-btn
                    outlined
                    data-cy="add-file-button"
                    style="background-color: rgb(238, 238, 238)"
                  >
                    {{ $t(sharedMessages.uploadCsvFile) }}
                  </v-btn>
                </div>
                <div
                  v-else
                  style="
                    display: flex;
                    align-items: center;
                    gap: 8px;
                    justify-content: center;
                    padding: 50px;
                  "
                >
                  <v-progress-circular
                    indeterminate
                    color="primary"
                    size="20"
                    width="2"
                  ></v-progress-circular>
                  <span>{{ $t(m.csvDownloading) }}</span>
                </div>
              </div>
            </v-card>
            <v-card-text
              v-if="csvFile"
              style="
                width: 90%;
                padding: 2px;
                display: flex;
                align-items: center;
                justify-content: space-between;
              "
            >
              <div style="width: 92%">
                <p
                  v-if="isValidFile"
                  style="margin-bottom: 2px; font-size: 18px"
                >
                  {{ csvFile?.name }}
                </p>
                <p
                  v-else
                  style="margin-bottom: 2px; font-size: 18px; color: red"
                >
                  Upload failed.
                </p>
                <p
                  v-if="isValidFile"
                  style="margin-bottom: 2px; font-size: 15px; color: gray"
                >
                  ({{ csvFile?.size }}kb)
                  {{
                    uploadProgress < 100
                      ? $t(m.csvHandleLoading)
                      : $t(m.csvHandleFinish)
                  }}
                </p>
                <p
                  v-else
                  style="margin-bottom: 2px; font-size: 15px; color: red"
                >
                  アップロード失敗
                </p>
                <v-progress-linear
                  :color="isValidFile ? 'primary' : 'error'"
                  :value="uploadProgress"
                  height="5"
                  style="width: 60%"
                ></v-progress-linear>
              </div>
              <div style="width: 8%">
                <v-btn
                  color="dark-grey"
                  icon
                  class="mt-2"
                  @click="removeCSVFile"
                >
                  <v-icon>mdi-delete</v-icon>
                </v-btn>
              </div>
            </v-card-text>
            <v-card-text>
              <a
                href="#"
                style="text-decoration: none"
                data-cy="download-csv-link"
                @click.prevent="handleDownloadClick"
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
            data-cy="cancel-button"
            :disabled="disableCancelButton"
            @click="handleCancelClick"
          >
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-btn
            color="primary"
            text
            data-cy="execute-button"
            :disabled="!disableExecutButton"
            :loading="isLoadingUpdate"
            @click="handleExecuteClick"
          >
            {{ $t(sharedMessages.execute) }}
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>

<script setup lang="ts">
import { computed, ref, watch } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { commitAddNotification } from '@/store/main/mutations';
import { store } from '@/store/index';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  csvDownloading: 'CSV をダウンロードしています...',
  csvHandleLoading: 'アップロード中......',
  csvHandleFinish: '完了',
  downloadCsvFile: '選択中のSDSから一括編集用のCSVファイルをダウンロードする',
});

const props = defineProps<{
  value: boolean;
  isLoadingUpdate: boolean;
  uploadProgress: number;
  isDownloadable: boolean;
  isPassValidation: boolean;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'downloadCSV'): void;
  (e: 'uploadCSV', file: File, hideParentModal: boolean): void;
  (e: 'upDateUploadProgress'): void;
  (e: 'updateisVisibleCSVValidationDialog'): void;
  (e: 'updateIsPassValidation'): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const csvFile = ref<File | null>(null);
const disableExecutButton = ref<boolean>(false);
const disableCancelButton = ref<boolean>(false);
const fileInputRef = ref<HTMLInputElement | null>(null);
const isValidFile = ref<boolean>(true);

watch(
  () => model.value,
  (newValue) => {
    if (newValue) {
      csvFile.value = null;
      disableExecutButton.value = false;
    }
  }
);

watch(
  () => props.isPassValidation,
  (newValue) => {
    disableExecutButton.value = newValue;
  }
);

watch(
  () => props.isLoadingUpdate,
  (newValue) => {
    if (!newValue) disableCancelButton.value = false;
  }
);

const closeDialog = () => {
  csvFile.value = null;
  model.value = false;
};

const handleCancelClick = () => {
  closeDialog();
};

const handleDownloadClick = () => {
  emit('downloadCSV');
};

const handleExecuteClick = () => {
  if (disableExecutButton.value && csvFile) {
    emit('updateisVisibleCSVValidationDialog');
  } else {
    commitAddNotification(store, {
      messageKey:
        'CSV ファイルをアップロードし、検証に合格する必要があります。',
      color: 'error',
    });
  }
};

const triggerFileInput = () => {
  if (fileInputRef.value) {
    fileInputRef.value.click();
    disableCancelButton.value = true;
    emit('updateIsPassValidation');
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
  if (fileInputRef.value) {
    fileInputRef.value.value = '';
  }
  if (csvFile.value) {
    if (csvFile.value) {
      if (!csvFile.value.name.toLowerCase().endsWith('.csv')) {
        isValidFile.value = false;
        disableCancelButton.value = false;
        commitAddNotification(store, {
          messageKey: 'CSVファイル以外アップロード不可にする。',
          color: 'error',
        });

        if (fileInputRef.value) {
          fileInputRef.value.value = '';
        }
        return;
      }
      isValidFile.value = true;
      emit('uploadCSV', csvFile.value, true);
    }
  } else {
    commitAddNotification(store, {
      messageKey: 'No file selected!',
      color: 'error',
    });
  }
  emit('upDateUploadProgress');
};

const removeCSVFile = () => {
  csvFile.value = null;
  disableExecutButton.value = false;
  disableCancelButton.value = false;
  emit('upDateUploadProgress');
};
</script>
