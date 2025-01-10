<template>
  <div class="d-flex justify-content-end">
    <v-btn
      depressed
      class="export-btn"
      color="primary"
      :disabled="!hasPermission(P.SDS_EXPORT)"
      @click="handleToggleDialog"
    >
      {{ $t(sharedMessages.export) }}
    </v-btn>
    <v-dialog
      v-model="isDialogOpen"
      class="dialog-container"
      width="752"
      scrollable
      @click:outside="handleCloseDialog"
      @keydown.esc="handleCloseDialog"
    >
      <v-card :loading="isExporting" style="color: #000 !important">
        <template #progress>
          <v-progress-linear
            color="primary"
            height="10"
            indeterminate
          ></v-progress-linear>
        </template>
        <v-card-title class="text-h5 lighten-2 title">
          {{ $t(m.exportDialogTitle) }}
          <img
            class="header-close"
            src="/img/icons/icon_close.svg"
            alt="close"
            width="30"
            height="30"
            @click="handleToggleDialog"
          />
        </v-card-title>

        <v-card-text class="py-5">
          {{ $t(m.exportInstructions) }}
          <v-form ref="exportForm" class="mt-6">
            <div class="selectable-card">
              <p class="mb-2">{{ $t(m.exportTarget) }}</p>
              <v-radio-group
                :value="exportSdsesTarget"
                class="mt-0"
                @change="handleChangeExportTarget"
              >
                <v-radio
                  active-class="selected"
                  value="all"
                  :label="$t(m.allSds)"
                ></v-radio>
                <v-radio
                  active-class="selected"
                  value="selected"
                  :disabled="selectedSdses.length === 0"
                >
                  <template #label>
                    {{
                      $t(m.selectedSds, {
                        count: isSelectedWholeSdses
                          ? total
                          : selectedSdses.length,
                      })
                    }}
                  </template>
                </v-radio>
              </v-radio-group>
            </div>
            <div class="selectable-card">
              <p class="mb-2">{{ $t(m.exportType) }}</p>
              <v-radio-group
                :value="exportSdsesType"
                class="mt-0"
                @change="handleChangeExportType"
              >
                <v-radio
                  active-class="selected"
                  value="normal"
                  :label="$t(m.excelExport)"
                ></v-radio>
                <v-radio
                  active-class="selected"
                  value="csv"
                  :label="$t(m.standardCsvExport)"
                ></v-radio>
                <v-radio
                  class="mt-2"
                  active-class="selected"
                  value="custom"
                  label="カスタム"
                ></v-radio>
              </v-radio-group>
            </div>
            <div
              v-if="exportFileType && selectableCharacterCode"
              class="selectable-card"
            >
              <p class="mb-2">{{ $t(m.exportCharacterCode) }}</p>
              <v-radio-group
                :value="exportSdsesCharacterCode"
                class="mt-0"
                @change="handleChangeExportCharacterCode"
              >
                <v-radio
                  active-class="selected"
                  value="utf-8"
                  :label="$t(m.utf8)"
                ></v-radio>
                <v-radio
                  active-class="selected"
                  value="shift-jis"
                  :label="$t(m.shiftJis)"
                ></v-radio>
              </v-radio-group>
            </div>
          </v-form>
          <p class="caution preline">
            {{ $t(m.exportCaution) }}
          </p>
        </v-card-text>

        <v-divider></v-divider>

        <v-card-actions class="my-4 mx-2">
          <v-spacer></v-spacer>
          <v-btn
            class="cancel-button"
            color="cancel"
            text
            outlined
            @click="handleCloseDialog"
          >
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-btn
            color="primary"
            class="execute-button"
            depressed
            @click="handleSubmitExport"
          >
            {{ $t(sharedMessages.execute) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue';
import { defineMessages } from '@/lib/i18n';

import store from '@/store';
import { usePermissionComposable } from '@/composables/usePermission';
import { Sds } from '@/interfaces/model/general/sds';

import {
  useSdsesExport,
  ExportSdsesTarget,
  ExportSdsesType,
  ExportSdsesCharacterCode,
  ExportOperations,
} from '@/composables/useSdsesExport';
import { commitAddNotification } from '@/store/main/mutations';
import {
  convertFilterParamsToRequest,
  SdsesFilterParams,
} from '@/composables/useSdsFilter';

const m = defineMessages({
  exportDialogTitle: '分析済みのデータをエクスポートしますか？',
  exportInstructions:
    'ご希望のエクスポート対象と種別を選択し「実行する」をクリックすると、ご自身のメールアドレスにファイルダウンロードURLが記載されたメールが送信されます。',
  exportTarget: 'エクスポート対象',
  allSds: '全てのSDS',
  selectedSds: '選択した{count}件のSDS',
  exportType: 'エクスポート種別',
  excelExport: 'Excelエクスポート',
  standardCsvExport: '標準CSVエクスポート',
  exportCharacterCode: 'エクスポート文字コード',
  utf8: 'UTF-8',
  shiftJis: 'Shift-JIS',
  exportCaution:
    '※ステータスが「分析完了」のみデータがエクスポートされます。（分析中のデータはエクスポートされません）\n※データ出力には最大で60分程度かかる可能性があります。',
});

const props = defineProps<{
  operations: ExportOperations;
  selectedSdses: Sds[];
  keywordList: string[];
  currentFilterParams: SdsesFilterParams;
  isSelectedWholeSdses: boolean;
  total?: number;
}>();

const isDialogOpen = ref<boolean>(false);
const isExporting = ref<boolean>(false);

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const {
  exportSdsesTarget,
  exportSdsesType,
  exportFileType,
  selectableCharacterCode,
  exportSdsesCharacterCode,
  resetExportSdsesForm,
  validateExportSdses,
  exportSdses,
} = useSdsesExport();

const handleToggleDialog = () => {
  isDialogOpen.value = !isDialogOpen.value;
};

const handleCloseDialog = () => {
  isDialogOpen.value = false;
  resetExportSdsesForm();
};

const handleChangeExportTarget = (value: ExportSdsesTarget): void => {
  exportSdsesTarget.value = value;
};

const handleChangeExportType = (value: ExportSdsesType): void => {
  if (exportSdsesType.value !== value) {
    exportFileType.value = undefined;
  }
  exportSdsesType.value = value;
};

const handleChangeExportCharacterCode = (
  value: ExportSdsesCharacterCode
): void => {
  exportSdsesCharacterCode.value = value;
};

const handleSubmitExport = async () => {
  const errorMessage = validateExportSdses();

  if (errorMessage) {
    commitAddNotification(store, {
      messageKey: errorMessage,
      color: 'error',
    });
    return;
  }

  isExporting.value = true;
  try {
    const response = await exportSdses(
      props.selectedSdses,
      convertFilterParamsToRequest(props.currentFilterParams),
      props.isSelectedWholeSdses
    );

    if (response?.data) {
      commitAddNotification(store, {
        messageKey: m.exportSuccess,
        color: 'success',
      });
    }
  } catch (e) {
    console.error(e);
    return;
  } finally {
    isExporting.value = false;
  }
  handleCloseDialog();
};
</script>

<style scoped lang="scss">
.preline {
  white-space: pre-line;
}
</style>
