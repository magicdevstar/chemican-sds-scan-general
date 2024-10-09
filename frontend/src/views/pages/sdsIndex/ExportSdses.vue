<template>
  <div class="d-flex justify-content-end">
    <v-btn
      depressed
      class="export-btn"
      color="primary"
      :disabled="!hasPermission(P.SDS_EXPORT)"
      @click="handleToggleDialog"
    >
      エクスポート
    </v-btn>
    <v-dialog
      v-model="isDialogOpen"
      width="500"
      @click:outside="handleCloseDialog"
      @keydown.esc="handleCloseDialog"
    >
      <v-card :loading="isExporting" style="color: #000 !important">
        <template slot="progress">
          <v-progress-linear
            color="primary"
            height="10"
            indeterminate
          ></v-progress-linear>
        </template>
        <v-card-title class="text-h5 lighten-2 title">
          分析済みのデータをエクスポートしますか？
        </v-card-title>

        <v-card-text class="py-5">
          ご希望のエクスポート対象と種別を選択し「実行する」をクリックすると、ご自身のメールアドレスにファイルダウンロードURLが記載されたメールが送信されます。

          <v-form ref="exportForm" class="mt-6">
            <div>
              <p class="mb-0 font-weight-bold">エクスポート対象</p>
              <v-radio-group
                row
                :value="exportSdsesTarget"
                class="mt-0"
                @change="handleChangeExportTarget"
              >
                <v-radio value="all" label="全てのSDS"></v-radio>
                <v-radio
                  value="selected"
                  :disabled="selectedSdses.length === 0"
                >
                  <template #label>
                    選択した{{
                      isSelectedWholeSdses ? total : selectedSdses.length
                    }}件のSDS
                  </template></v-radio
                >
              </v-radio-group>
            </div>
            <div>
              <p class="mb-0 font-weight-bold">エクスポート種別</p>
              <v-radio-group
                row
                :value="exportSdsesType"
                class="mt-0"
                @change="handleChangeExportType"
              >
                <v-radio value="normal" label="通常エクスポート"></v-radio>
                <v-radio value="csv" label="通常CSVエクスポート"></v-radio>
                <v-radio
                  class="mt-2"
                  value="simple"
                  label="CREATE SIMPLEエクスポート"
                ></v-radio>
              </v-radio-group>
            </div>
            <div v-if="exportSdsesType === 'csv'">
              <p class="mb-0 font-weight-bold">エクスポート形式</p>
              <v-radio-group
                row
                :value="exportSdsesFormat"
                class="mt-0 d-flex ga-2"
                @change="handleChangeExportFormat"
              >
                <v-radio value="sds" label="SDS単位"></v-radio>
                <v-radio value="product" label="製品単位"></v-radio>
                <v-radio value="chemical" label="化学物質単位"></v-radio>
              </v-radio-group>
            </div>
            <div
              v-if="exportSdsesType === 'csv' || exportSdsesType === 'simple'"
            >
              <p class="mb-0 font-weight-bold">エクスポート文字コード</p>
              <v-radio-group
                row
                :value="exportSdsesCharacterCode"
                class="mt-0"
                @change="handleChangeExportCharacterCode"
              >
                <v-radio value="utf-8" label="UTF-8"></v-radio>
                <v-radio value="shift-jis" label="Shift-JIS"></v-radio>
              </v-radio-group>
            </div>
          </v-form>
          <p class="caution">
            ※ステータスが「分析完了」「編集中」「完了」のみデータがエクスポートされます。（分析中のデータはエクスポートされません）
            <br />
            ※データ出力には最大で60分程度かかる可能性があります。
          </p>
        </v-card-text>

        <v-divider></v-divider>

        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn
            class="font-weight-bold"
            color="cancel"
            text
            @click="handleCloseDialog"
          >
            キャンセル
          </v-btn>
          <v-btn
            color="primary"
            class="font-weight-bold"
            text
            @click="handleSubmitExport"
          >
            実行する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue';
import axios from 'axios';

import store from '@/store';
import { usePermissionComposable } from '@/composables/usePermission';
import { Sds } from '@/interfaces/model/general/sds';

import {
  useSdsesExport,
  ExportSdsesTarget,
  ExportSdsesType,
  ExportSdsesFormat,
  ExportSdsesCharacterCode,
} from '@/composables/useSdsesExport';
import { commitAddNotification } from '@/store/main/mutations';
import {
  convertFilterParamsToRequest,
  SdsesFilterParams,
} from '@/composables/useSdsFilter';

const props = defineProps<{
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
  exportSdsesFormat,
  exportSdsesCharacterCode,
  validateExportSdses,
  exportSdses,
} = useSdsesExport();

const handleToggleDialog = () => {
  isDialogOpen.value = !isDialogOpen.value;
};

const handleCloseDialog = () => {
  isDialogOpen.value = false;
  exportSdsesTarget.value = undefined;
  exportSdsesType.value = undefined;
  exportSdsesFormat.value = undefined;
  exportSdsesCharacterCode.value = 'utf-8';
};

const handleChangeExportTarget = (value: ExportSdsesTarget): void => {
  exportSdsesTarget.value = value;
};

const handleChangeExportType = (value: ExportSdsesType): void => {
  exportSdsesType.value = value;
};

const handleChangeExportFormat = (value: ExportSdsesFormat): void => {
  exportSdsesFormat.value = value;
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
      content: errorMessage,
      color: 'error',
    });
    return;
  }

  isExporting.value = true;
  try {
    const response = await exportSdses(props.selectedSdses, {
      ...convertFilterParamsToRequest(props.currentFilterParams),
      keyword_list: props.keywordList,
    });

    if (response && response.data) {
      commitAddNotification(store, {
        content:
          'エクスポートを受け付けました。お客様のメールアドレスにエクセルファイルへのURLが記載されたメールが届きますので、そちらのURLからEXCELファイルをダウンロードしてください。データ出力には最大で60分程度かかる可能性があります',
        color: 'success',
      });
    }
  } catch (e) {
    let errorMessage = 'サーバーでエラーが発生しました';
    if (axios.isAxiosError(e) && e.response?.data.detail) {
      errorMessage = e.response.data.detail;
    } else if ((e as Error).message) {
      errorMessage = (e as Error).message;
    }

    commitAddNotification(store, {
      content: errorMessage,
      color: 'error',
    });
    return;
  } finally {
    isExporting.value = false;
  }
  handleCloseDialog();
};
</script>
