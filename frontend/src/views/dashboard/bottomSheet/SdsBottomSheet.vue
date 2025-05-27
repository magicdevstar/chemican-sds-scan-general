<template>
  <div>
    <BaseBottomSheet :show="selectedSdses.length > 0">
      <div class="d-flex align-center">
        <v-btn
          v-if="isOperationVisible"
          :color="isVisible ? 'transparent' : ''"
          :borderless="isVisible"
          :depressed="isVisible"
          :class="isVisible ? 'white--text' : ''"
          @click="toggleVisible"
        >
          {{ $t(sharedMessages.bulkOperations) }}
          <v-icon v-if="isVisible" color="white" right>
            mdi-close-circle
          </v-icon>
        </v-btn>
        <div v-if="isVisible">
          <v-btn
            v-if="isEditable"
            elevation="0"
            class="ml-3"
            :loading="isLoadingUpdate"
            :disabled="
              isLoadingUpdate || !hasPermission(P.SDS_EDIT_OWN_DEPARTMENT)
            "
            @click="isBulkUpdateDialogVisible = true"
          >
            {{ $t(sharedMessages.bulkEdit) }}
          </v-btn>
          <v-btn
            elevation="0"
            class="ml-3"
            :loading="isLoadingUpdate"
            :disabled="
              isLoadingUpdate || !hasPermission(P.SDS_EDIT_OWN_DEPARTMENT)
            "
            @click="isCsvUploadDownloadDialogVisible = true"
          >
            {{ $t(sharedMessages.bulkEditWithCsv) }}
          </v-btn>
          <templete v-if="false">
            <v-tooltip
              v-if="!hasPermission(P.SDS_DOWNLOAD)"
              bottom
              color="error"
            >
              <template #activator="{ on, attrs }">
                <v-btn
                  elevation="0"
                  class="ml-3"
                  :disabled="!hasPermission(P.SDS_DOWNLOAD)"
                  v-bind="attrs"
                  v-on="on"
                >
                  {{ $t(m.bulkPDFDownload) }}
                </v-btn>
              </template>
              <span>
                {{ $t(sharedMessages.planNotAllow) }}
              </span>
            </v-tooltip>
            <v-btn
              v-else
              elevation="0"
              class="ml-3"
              @click="isDownloadDialogVisible = true"
            >
              {{ $t(m.bulkPDFDownload) }}
            </v-btn>
          </templete>
        </div>

        <div class="sds-selected-bottom-sheet-message text-button">
          <div v-if="isSelectedWholeSdses">
            {{ $t(m.selectedAllSdsInList, { total }) }}
            <v-btn
              depressed
              color="#D9F2EA"
              class="primary--text"
              @click="resetSelectedSdses"
            >
              {{ $t(m.clearSelection) }}
            </v-btn>
          </div>
          <div v-else-if="isSelectedAllSdses">
            {{ $t(m.selectedAllSdsOnPage, { count: selectedSdses.length }) }}
            <v-btn
              depressed
              color="#D9F2EA"
              class="primary--text"
              @click="toggleWholeSelectedSdses(true)"
            >
              {{ $t(m.allSelectSDS, { total }) }}
            </v-btn>
          </div>
          <div v-else>
            {{ $t(m.selectedCount, { count: selectedSdses.length }) }}
          </div>
        </div>
      </div>
      <div>
        <v-btn
          v-if="isDownloadable"
          elevation="0"
          class="ml-3"
          @click="download"
          >{{ $t(sharedMessages.csvDownload) }}</v-btn
        >

        <v-btn
          elevation="0"
          color="error"
          class="ml-3"
          :loading="isLoadingDelete"
          :disabled="isLoadingDelete || !hasPermission(P.SDS_DELETE)"
          @click="isDeleteDialogVisible = true"
        >
          {{ $t(m.fileDelete) }}
        </v-btn>
      </div>
    </BaseBottomSheet>
    <BulkUpdateDialog
      v-model="isBulkUpdateDialogVisible"
      :selected-sdses="selectedSdses"
      :selected-sds-count="isSelectedWholeSdses ? total : selectedSdses.length"
      @update="updateSelectedSdses"
    />
    <SdsBulkOperationsDialog
      v-model="isCsvUploadDownloadDialogVisible"
      :total-changed-number="totalChangedNumber"
      :upload-process-number="uploadProcessNumber"
      :fetch-sdses-process-string="fetchSdsesProcessString"
      :is-downloadable="isDownloadable"
      :is-uploadable="isUploadable"
      @downloadCSV="downloadSelectedSdsesCSV"
      @csvFileValidate="csvFileValidate"
    />
    <BulkDeleteDialog
      v-model="isDeleteDialogVisible"
      :selected-sds-count="isSelectedWholeSdses ? total : selectedSdses.length"
      @delete="deleteSelectedSdses"
    />
    <BulkDownloadDialog
      v-model="isDownloadDialogVisible"
      :pdf-download-count="pdfDownloadCount"
      @download="downloadSelectedSdsesPDF"
    />
  </div>
</template>

<script setup lang="ts">
import { PropType, ref, watch } from 'vue';
import BaseBottomSheet from '@/views/base/BaseBottomSheet.vue';
import { Sds } from '@/interfaces/model/general/sds';
import { UpdateCompanySdsesRequestBody } from '@/interfaces/api/general/company';
import BulkDeleteDialog from '@/views/dashboard/bottomSheet/BulkDeleteDialog.vue';
import BulkUpdateDialog from '@/views/dashboard/bottomSheet/BulkUpdateDialog.vue';
import BulkDownloadDialog from '@/views/dashboard/bottomSheet/BulkDownloadDialog.vue';
import SdsBulkOperationsDialog from '@/views/dashboard/bottomSheet/SdsBulkOperationsDialog.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { csvItem } from '@/utils/csvValidation';

const m = defineMessages({
  // selectedAll: '一覧のSDS{total}件をすべて選択',
  selectedAllSdsInList: 'SDS一覧内の{total}件のすべてが選択されています。',
  clearSelection: '選択をクリア',
  selectedAllSdsOnPage:
    'このページ内のSDS{count}件のすべてが選択されています。',
  // selectAllSdsInList: '一覧のSDS{total}件をすべて選択',
  selectedCount: '{count}件選択中',
  fileDelete: 'ファイル削除',
  allSelectSDS: '全SDS{total}件をすべて選択',
  bulkPDFDownload: 'SDSダウンロード',
});

const props = defineProps({
  total: {
    type: Number,
    default: 0,
  },
  totalChangedNumber: {
    type: Number,
    default: 0,
  },
  fetchSdsesProcessString: {
    type: String,
    default: '',
  },
  uploadProcessNumber: {
    type: Number,
    default: 0,
  },
  pdfDownloadCount: {
    type: Number,
    default: 0,
  },
  isSelectedAllSdses: {
    type: Boolean,
    default: false,
    required: false,
  },
  isSelectedWholeSdses: {
    type: Boolean,
    default: false,
    required: false,
  },
  selectedSdses: {
    type: Array as PropType<Sds[]>,
    default: () => [],
  },
  isEditable: {
    type: Boolean,
    default: false,
    required: false,
  },
  isDownloadable: {
    type: Boolean,
    default: false,
    required: false,
  },
  isUploadable: {
    type: Boolean,
    default: false,
    required: false,
  },
  isLoadingDelete: {
    type: Boolean,
    default: false,
    required: false,
  },
  isLoadingUpdate: {
    type: Boolean,
    default: false,
    required: false,
  },
  is_operation_visible: {
    type: Boolean,
  },
  isDisableSdsBulkCsvDialog: {
    type: Boolean,
    default: false,
    required: false,
  },
  toggleWholeSelectedSdses: {
    type: Function as PropType<(check: boolean) => void>,
    required: false,
    default: (check) => check,
  },
  resetSelectedSdses: {
    type: Function as PropType<(check: boolean) => void>,
    required: false,
    default: (check) => check,
  },
});

const emits = defineEmits<{
  (e: 'downloadPDF'): void;
  (e: 'download'): void;
  (e: 'delete'): void;
  (
    e: 'update',
    form: Omit<UpdateCompanySdsesRequestBody, 'sds_uuid_list'>
  ): void;
  (e: 'downloadCSV'): void;
  (
    e: 'csvFileValidate',
    csvDataArray: csvItem[],
    hideParentModal: boolean
  ): void;
}>();

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const download = (): void => {
  emits('download');
};

const deleteSelectedSdses = (): void => {
  emits('delete');
};

const downloadSelectedSdsesCSV = (): void => {
  emits('downloadCSV');
};

const csvFileValidate = (
  csvDataArray: csvItem[],
  hideParentModal: boolean
): void => {
  emits('csvFileValidate', csvDataArray, hideParentModal);
};

const toggleVisible = () => {
  isVisible.value = !isVisible.value;
};

const updateSelectedSdses = (
  form: Omit<UpdateCompanySdsesRequestBody, 'sds_uuid_list'>
): void => {
  emits('update', form);
};

const downloadSelectedSdsesPDF = () => {
  emits('downloadPDF');
};

const isDeleteDialogVisible = ref(false);
const isBulkUpdateDialogVisible = ref(false);
const isCsvUploadDownloadDialogVisible = ref(false);
const isDownloadDialogVisible = ref(false);
const isVisible = ref(false);
const isOperationVisible = props.is_operation_visible;

watch(
  () => props.selectedSdses.length,
  (newLength) => {
    if (newLength === 0) {
      isVisible.value = false;
    }
  }
);

watch(
  () => props.isDisableSdsBulkCsvDialog,
  (newVal) => {
    isCsvUploadDownloadDialogVisible.value = newVal;
  }
);
</script>

<style scoped></style>
