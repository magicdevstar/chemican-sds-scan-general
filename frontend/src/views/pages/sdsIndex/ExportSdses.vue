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
      class="dialog-container"
      width="752"
      scrollable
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
        <v-card-title class="header">
          <span class="header-title"
            >分析済みのデータをエクスポートしますか？</span
          >
          <img
            class="header-close"
            src="/img/icons/icon_close.svg"
            alt="close"
            width="30"
            height="30"
            @click="handleToggleDialog"
          />
        </v-card-title>

        <v-card-text class="contents py-5">
          ご希望のエクスポート対象と種別を選択し「実行する」をクリックすると、ご自身のメールアドレスにファイルダウンロードURLが記載されたメールが送信されます。
          <v-form ref="exportForm" class="mt-6 export-form">
            <div class="selectable-card">
              <p class="mb-2">エクスポート対象</p>
              <v-radio-group
                :value="exportSdsesTarget"
                class="mt-0"
                @change="handleChangeExportTarget"
              >
                <v-radio
                  active-class="selected"
                  value="all"
                  label="全てのSDS"
                ></v-radio>
                <v-radio
                  active-class="selected"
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
            <div class="selectable-card">
              <p class="mb-2">エクスポート種別</p>
              <v-radio-group
                :value="exportSdsesType"
                class="mt-0"
                @change="handleChangeExportType"
              >
                <v-radio
                  active-class="selected"
                  value="normal"
                  label="標準"
                ></v-radio>
                <div class="export-custom">
                  <v-radio
                    :disabled="!operations.custom"
                    active-class="selected"
                    value="custom"
                    label="カスタム"
                  ></v-radio>
                  <v-tooltip v-if="!operations.custom" right>
                    <template #activator="{ on, attrs }">
                      <img
                        v-bind="attrs"
                        class="help-icon"
                        src="/img/icons/icon_help.svg"
                        alt="カスタムとは？"
                        width="30"
                        height="30"
                        v-on="on"
                      />
                    </template>
                    <span class="tooltip-message">
                      {{ generateInactiveMessage('データ形式カスタマイズ') }}
                    </span>
                  </v-tooltip>
                </div>
              </v-radio-group>
            </div>
            <template v-if="exportSdsesType === 'normal'">
              <div class="selectable-card">
                <p class="mb-2">ファイル形式</p>
                <v-radio-group
                  :value="exportFileType"
                  class="mt-0"
                  @change="handleChangeFileType"
                >
                  <v-radio
                    v-for="(operation, i) in operations.normal"
                    :key="i"
                    active-class="selected"
                    :value="operation.name"
                    :label="operation.name"
                  >
                  </v-radio>
                </v-radio-group>
              </div>
              <div
                v-if="
                  operations.normal.find(
                    (value) => value.name === exportFileType && value.formats
                  )
                "
                class="selectable-card"
              >
                <p class="mb-2">エクスポート形式</p>
                <v-radio-group
                  :value="exportSdsesFormat"
                  class="mt-0 d-flex ga-2"
                  @change="handleChangeExportFormat"
                >
                  <v-radio
                    v-for="(format, i) in operations.normal.find(
                      (value) => value.name === exportFileType
                    )?.formats"
                    :key="i"
                    active-class="selected"
                    :value="format"
                    :label="format"
                  ></v-radio>
                </v-radio-group>
              </div>
            </template>
            <template v-if="exportSdsesType === 'custom' && operations.custom">
              <div class="selectable-card">
                <p class="mb-2">ファイル形式</p>
                <v-radio-group
                  :value="exportFileType"
                  class="mt-0"
                  @change="handleChangeFileType"
                >
                  <v-radio
                    v-for="(operation, i) in operations.custom"
                    :key="i"
                    active-class="selected"
                    :value="operation.name"
                    :label="operation.name"
                  ></v-radio>
                </v-radio-group>
              </div>
              <div
                v-if="
                  operations.custom?.find(
                    (value) => value.name === exportFileType && value.formats
                  )
                "
                class="selectable-card"
              >
                <p class="mb-2">エクスポート形式</p>
                <v-radio-group
                  :value="exportSdsesFormat"
                  class="mt-0 d-flex ga-2"
                  @change="handleChangeExportFormat"
                >
                  <v-radio
                    v-for="(format, i) in operations.custom.find(
                      (value) => value.name === exportFileType
                    )?.formats"
                    :key="i"
                    active-class="selected"
                    :value="format"
                    :label="format"
                  ></v-radio>
                </v-radio-group>
              </div>
            </template>
            <div
              v-if="exportFileType && selectableCharacterCode"
              class="selectable-card"
            >
              <p class="mb-2">エクスポート文字コード</p>
              <v-radio-group
                :value="exportSdsesCharacterCode"
                class="mt-0"
                @change="handleChangeExportCharacterCode"
              >
                <v-radio
                  active-class="selected"
                  value="shift-jis"
                  label="Shift-JIS（Windows推奨）"
                ></v-radio>
                <v-radio
                  active-class="selected"
                  value="utf-8"
                  label="UTF-8"
                ></v-radio>
              </v-radio-group>
            </div>
          </v-form>
          <ul class="caution">
            <li>
              ステータスが「分析完了」のみデータがエクスポートされます。（分析中のデータはエクスポートされません）
            </li>
            <li>データ出力には最大で60分程度かかる可能性があります。</li>
          </ul>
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
            キャンセル
          </v-btn>
          <v-btn
            color="primary"
            class="execute-button"
            depressed
            @click="handleSubmitExport"
          >
            エクスポートを実行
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
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';

const props = defineProps<{
  operations: ExportOperations;
  selectedSdses: Sds[];
  keywordList: string[];
  currentFilterParams: SdsesFilterParams;
  isSelectedWholeSdses: boolean;
  total?: number;
}>();

const emits = defineEmits<{
  (e: 'successSubmitExportAction'): void;
}>();

const isDialogOpen = ref<boolean>(false);
const isExporting = ref<boolean>(false);

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const {
  exportSdsesTarget,
  exportSdsesType,
  exportFileType,
  exportSdsesFormat,
  selectableCharacterCode,
  exportSdsesCharacterCode,
  resetExportSdsesForm,
  validateExportSdses,
  exportSdses,
} = useSdsesExport();
const { generateInactiveMessage } = useCompanyFeatureComposable();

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
    // エクスポート種別を変更した場合はファイル形式、エクスポート形式を選択し直しにする
    exportFileType.value = undefined;
    exportSdsesFormat.value = undefined;
  }
  exportSdsesType.value = value;
};

const handleChangeFileType = (value: string): void => {
  if (exportFileType.value !== value) {
    // ファイル形式を変更した場合は、エクスポート形式を選択し直しにする
    exportSdsesFormat.value = undefined;
  }
  exportFileType.value = value;
  selectableCharacterCode.value =
    props.operations[exportSdsesType.value]?.find(
      (value) => value.name === exportFileType.value
    )?.selectable_character_code ?? false;
};

const handleChangeExportFormat = (value: string): void => {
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
    const response = await exportSdses(
      props.selectedSdses,
      convertFilterParamsToRequest(props.currentFilterParams),
      props.isSelectedWholeSdses
    );

    if (response?.data) {
      commitAddNotification(store, {
        content:
          'エクスポートを受け付けました。お客様のメールアドレスにエクスポートしたファイルのURLが記載されたメールが届きますので、そちらのURLからファイルをダウンロードしてください。データ出力には最大で60分程度かかる可能性があります',
        color: 'success',
      });

      emits('successSubmitExportAction');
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

<style lang="scss">
@import './ExportSdses.scss';
</style>
