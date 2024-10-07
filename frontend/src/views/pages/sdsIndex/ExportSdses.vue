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
                <v-radio
                  value="simple"
                  label="CREATE SIMPLEエクスポート"
                ></v-radio>
              </v-radio-group>
            </div>
            <div v-if="exportSdsesType === 'simple'">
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

import store from '@/store';
import { usePermissionComposable } from '@/composables/usePermission';
import { Sds } from '@/interfaces/model/general/sds';
import { CompanySdsesFilter } from '@/interfaces/api/general/company';

import {
  useSdsesExport,
  ExportSdsesTarget,
  ExportSdsesType,
  ExportSdsesCharacterCode,
} from '@/composables/useSdsesExport';
import { commitAddNotification } from '@/store/main/mutations';

const props = defineProps<{
  selectedSdses: Sds[];
  getSdsesFilter: () => CompanySdsesFilter;
  isSelectedWholeSdses: {
    type: boolean,
    default: false,
  },
  total: {
    type: number,
    default: 0,
  },
}>();

const isDialogOpen = ref<boolean>(false);
const isExporting = ref<boolean>(false);

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const {
  exportSdsesTarget,
  exportSdsesType,
  exportSdsesCharacterCode,
  validateExportSdses,
  exportSdses,
} = useSdsesExport();

const handleToggleDialog = () => {
  isDialogOpen.value = !isDialogOpen.value;
};

const handleCloseDialog = () => {
  isDialogOpen.value = false;
};

const handleChangeExportTarget = (value: ExportSdsesTarget): void => {
  exportSdsesTarget.value = value;
};
const handleChangeExportType = (value: ExportSdsesType): void => {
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
      content: 'エクスポート文字コードを指定してください',
      color: 'error',
    });
    return;
  }

  isExporting.value = true;
  try {
    const response = await exportSdses(
      props.selectedSdses,
      props.getSdsesFilter()
    );

    if (response && response.data) {
      commitAddNotification(store, {
        content:
          'エクスポートを受け付けました。お客様のメールアドレスにエクセルファイルへのURLが記載されたメールが届きますので、そちらのURLからEXCELファイルをダウンロードしてください。データ出力には最大で60分程度かかる可能性があります',
        color: 'success',
      });
    }
  } finally {
    isExporting.value = false;
  }
};
</script>
