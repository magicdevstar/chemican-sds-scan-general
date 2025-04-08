<template>
  <v-dialog v-model="model" width="500" persistent>
    <BaseFormCard :header="$t(sharedMessages.bulkEditWithCsv)">
      <template #content>
        <v-container>
          <v-row align="center" justify="center">
            <v-card
              v-if="!csvFile"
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
            <v-card
              v-if="csvFile"
              class="my-6"
              outlined
              width="90%"
              style="
                border: dashed 1px rgba(0, 0, 0, 0.37);
                border-radius: 10px;
                cursor: pointer;
              "
              data-cy="csv-upload-area"
            >
              <v-card-text
                style="
                  width: 100%;
                  padding: 30px;
                  display: flex;
                  align-items: center;
                  justify-content: space-between;
                "
              >
                <div style="width: 92%">
                  <p
                    :style="{
                      marginBottom: '2px',
                      fontSize: '18px',
                      color: isValidFile ? '' : 'red',
                    }"
                  >
                    {{ csvFile?.name }}
                  </p>
                  <p
                    v-if="isValidFile"
                    style="margin-bottom: 2px; font-size: 15px; color: gray"
                  >
                    ({{ csvFile?.size }}kb)
                    <span :style="uploadProgress === 100 ? 'color: green' : ''">
                      {{
                        uploadProgress < 100
                          ? $t(m.csvHandleLoading)
                          : $t(m.csvHandleFinish)
                      }}
                    </span>
                  </p>
                  <p
                    v-else
                    style="margin-bottom: 2px; font-size: 15px; color: red"
                  >
                    {{ $t(m.csvFileUploadFailed) }}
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
              <v-card-text
                v-if="showValidationProcess"
                style="width: 100%; padding-left: 30px"
              >
                <div v-if="fetchSdsesProcessString === ''">
                  {{
                    $t(m.csvValidationProcess, {
                      uploadCount: uploadProcessNumber,
                      totalCount: totalChangedNumber,
                    })
                  }}
                </div>
                <div v-else>
                  {{ $t(fetchSdsesProcessString) }}
                </div>
              </v-card-text>
            </v-card>
            <v-card-text
              v-if="!csvFile"
              style="display: flex; flex-direction: column; padding-left: 24px"
            >
              <span style="color: red; margin-bottom: 5px">{{
                $t(m.csvSDSUploadLimitCount)
              }}</span>
              <a
                href="#"
                style="text-decoration: none"
                data-cy="download-csv-link"
                @click.prevent="handleDownloadClick"
              >
                <span style="display: flex">
                  {{ $t(m.downloadCsvFile) }}
                  <svg
                    width="20"
                    height="20"
                    viewBox="0 0 20 20"
                    fill="none"
                    xmlns="http://www.w3.org/2000/svg"
                  >
                    <path
                      d="M9.99992 13.3333L5.83325 9.16665L6.99992 7.95831L9.16658 10.125V3.33331H10.8333V10.125L12.9999 7.95831L14.1666 9.16665L9.99992 13.3333ZM4.99992 16.6666C4.54159 16.6666 4.14922 16.5035 3.82284 16.1771C3.49645 15.8507 3.33325 15.4583 3.33325 15V12.5H4.99992V15H14.9999V12.5H16.6666V15C16.6666 15.4583 16.5034 15.8507 16.177 16.1771C15.8506 16.5035 15.4583 16.6666 14.9999 16.6666H4.99992Z"
                      fill="#0F8277"
                    />
                  </svg>
                </span>
              </a>
              <v-divider style="margin-top: 30px"></v-divider>
            </v-card-text>
          </v-row>
        </v-container>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn
            color="cancel"
            text
            data-cy="cancel-button"
            style="font-weight: bold"
            :disabled="isUploadable"
            @click="handleCancelClick"
          >
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-btn
            color="primary"
            text
            data-cy="execute-button"
            style="font-weight: bold"
            :disabled="!csvFile || !isValidFile"
            :loading="isUploadable"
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
import { parseCSV, csvItem } from '@/utils/csvValidation';

const m = defineMessages({
  csvDownloading: 'CSV をダウンロードしています...',
  csvHandleLoading: 'アップロード中......',
  csvFileUploadFailed: 'アップロード失敗',
  csvSDSUploadLimitCount:
    '※一括編集できるSDSのファイル数は10,000件が上限です。',
  csvHandleFinish: 'アップロード完了',
  downloadCsvFile: '選択中のSDSから一括編集用のCSVファイルをダウンロードする',
  csvValidationProcess: '検証中({uploadCount})/合計({totalCount})',
});

const props = defineProps<{
  value: boolean;
  isDownloadable: boolean;
  isUploadable: boolean;
  totalChangedNumber: number;
  uploadProcessNumber: number;
  fetchSdsesProcessString: string;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'downloadCSV'): void;
  (
    e: 'csvFileValidate',
    csvDataArray: csvItem[],
    hideParentModal: boolean
  ): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const csvFile = ref<File | null>(null);
const fileInputRef = ref<HTMLInputElement | null>(null);
const isValidFile = ref<boolean>(true);
const uploadProgress = ref<number>(0);
const parseCSVData = ref<csvItem[]>([]);
const showValidationProcess = ref<boolean>(false);

watch(
  () => model.value,
  (newValue) => {
    if (newValue) {
      csvFile.value = null;
    }
  }
);

const closeDialog = () => {
  csvFile.value = null;
  model.value = false;
  showValidationProcess.value = false;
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
    commitAddNotification(store, {
      messageKey: 'CSVファイル以外アップロード不可にする。',
      color: 'error',
    });
  }
};

const handleFileUpload = async (e: Event | DragEvent) => {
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
        commitAddNotification(store, {
          messageKey: 'CSVファイル以外アップロード不可にする。',
          color: 'error',
        });

        if (fileInputRef.value) {
          fileInputRef.value.value = '';
        }
        return;
      } else {
        isValidFile.value = true;
        uploadProgress.value = 0;
        const parsedData = await parseCSV(csvFile.value);
        if (parsedData) {
          uploadProgress.value = 100;
          parseCSVData.value = parsedData;
        }
      }
    }
  } else {
    commitAddNotification(store, {
      messageKey: 'No file selected!',
      color: 'error',
    });
  }
};

const handleExecuteClick = () => {
  if (parseCSVData.value) {
    showValidationProcess.value = true;
    emit('csvFileValidate', parseCSVData.value, true);
  }
};

const removeCSVFile = () => {
  csvFile.value = null;
  showValidationProcess.value = false;
  uploadProgress.value = 0;
};
</script>
