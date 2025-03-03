<template>
  <v-dialog
    :value="isOpen"
    class="dialog-container"
    width="500"
    scrollable
    @click:outside="handleCloseDialog"
    @keydown.esc="handleCloseDialog"
  >
    <v-card :loading="isSubmitting" style="color: #000 !important">
      <template slot="progress">
        <v-progress-linear
          color="primary"
          height="10"
          indeterminate
        ></v-progress-linear>
      </template>
      <v-card-title class="header">
        <span class="header-title">
          {{ props.exportSettingId ? $t(m.editTitle) : $t(m.createTitle) }}
        </span>
      </v-card-title>

      <v-card-text class="contents py-5">
        <v-form ref="exportForm" class="mt-2 export-form">
          <div class="mb-n6">
            <v-text-field
              v-model="name"
              :rules="[required, limit20]"
              :label="$t(sharedMessages.name)"
              name="name"
              type="text"
              outlined
              dense
            />
            <v-text-field
              v-model="description"
              :rules="[required, limit100]"
              :label="$t(sharedMessages.description)"
              name="description"
              type="text"
              outlined
              dense
            />
          </div>
          <div class="export-settings">
            <div class="selectable-card">
              <p class="mb-2">{{ $t(messages.exportType) }}</p>
              <v-radio-group
                :value="exportType"
                class="mt-0"
                @change="handleChangeExportType"
              >
                <v-radio
                  active-class="selected"
                  value="normal"
                  :label="$t(sharedMessages.default)"
                ></v-radio>
                <div class="export-custom">
                  <v-radio
                    :disabled="!operations.custom"
                    active-class="selected"
                    value="custom"
                    :label="$t(messages.custom)"
                  ></v-radio>
                  <v-tooltip v-if="!operations.custom" right>
                    <template #activator="{ on, attrs }">
                      <img
                        v-bind="attrs"
                        class="help-icon"
                        src="/img/icons/icon_help.svg"
                        :alt="$t(messages.whatIsCustom)"
                        width="30"
                        height="30"
                        v-on="on"
                      />
                    </template>
                    <span class="tooltip-message">
                      {{
                        generateInactiveMessage(
                          $tc(messages.dataFormatCustomization)
                        )
                      }}
                    </span>
                  </v-tooltip>
                </div>
              </v-radio-group>
            </div>
            <template v-if="exportType === 'normal'">
              <div class="selectable-card">
                <p class="mb-2">{{ $t(messages.exportFileFormat) }}</p>
                <v-radio-group
                  :value="exportFileFormat"
                  class="mt-0"
                  @change="handleChangeExportFileFormat"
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
                    (value) => value.name === exportFileFormat && value.formats
                  )
                "
                class="selectable-card"
              >
                <p class="mb-2">{{ $t(messages.exportFormat) }}</p>
                <v-radio-group
                  :value="exportFormat"
                  class="mt-0 d-flex ga-2"
                  @change="handleChangeExportFormat"
                >
                  <v-radio
                    v-for="(format, i) in operations.normal.find(
                      (value) => value.name === exportFileFormat
                    )?.formats"
                    :key="i"
                    active-class="selected"
                    :value="format"
                    :label="format"
                  ></v-radio>
                </v-radio-group>
              </div>
            </template>
            <template v-if="exportType === 'custom' && operations.custom">
              <div class="selectable-card">
                <p class="mb-2">{{ $t(messages.exportFileFormat) }}</p>
                <v-radio-group
                  :value="exportFileFormat"
                  class="mt-0"
                  @change="handleChangeExportFileFormat"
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
                    (value) => value.name === exportFileFormat && value.formats
                  )
                "
                class="selectable-card"
              >
                <p class="mb-2">{{ $t(m.exportFormat) }}</p>
                <v-radio-group
                  :value="exportFormat"
                  class="mt-0 d-flex ga-2"
                  @change="handleChangeExportFormat"
                >
                  <v-radio
                    v-for="(format, i) in operations.custom.find(
                      (value) => value.name === exportFileFormat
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
              v-if="exportFileFormat && selectableCharacterCode"
              class="selectable-card"
            >
              <p class="mb-2">{{ $t(messages.exportCharacterCode) }}</p>
              <v-radio-group
                :value="exportCharacterCode"
                class="mt-0"
                @change="handleChangeExportCharacterCode"
              >
                <v-radio
                  active-class="selected"
                  value="shift-jis"
                  :label="$t(messages.formatShiftJis)"
                ></v-radio>
                <v-radio
                  active-class="selected"
                  value="utf-8"
                  label="UTF-8"
                ></v-radio>
              </v-radio-group>
            </div>
          </div>
          <div>
            <p class="item-label mb-2">{{ $t(messages.scheduledExportDate) }}</p>
            <p class="caution">
              {{ $t(messages.cautionExportDate) }}
              <br />
              {{ $t(messages.cautionExportTiming) }}
            </p>
          </div>
          <div>
            <p class="item-label mb-2">{{ $t(messages.recipient) }}</p>
          </div>
          <div>
            <p class="item-label mb-2">{{ $t(messages.recipientCc) }}</p>
            <p class="caution">
              {{ $t(messages.cautionMacCc) }}
            </p>
          </div>
        </v-form>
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
          :loading="isSubmitting"
          @click="handleSubmit"
        >
          {{ props.exportSettingId ? $t(m.editButton) : $t(m.createButton) }}
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { ref, onMounted, watch } from 'vue';
import store from '@/store';
import {
  ExportSdsesType,
  ExportSdsesCharacterCode,
  ExportOperations,
} from '@/composables/useSdsesExport';
import { commitAddNotification } from '@/store/main/mutations';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import { defineMessages } from '@/lib/i18n';
import { required } from '@/lib/rule';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';
import messages from './messages';

const $t = i18n.t.bind(i18n);

export type ExportFrequency = 'daily' | 'weekly' | 'monthly';
export type ExportDatePattern = '1' | '5' | '10' | '15' | '20' | '25' | 'end';
export type ExportDayOfWeek =
  | 'sunday'
  | 'monday'
  | 'tuesday'
  | 'wednesday'
  | 'thursday'
  | 'friday'
  | 'saturday';

// MEMO: 現時点で新規と編集に差がないため同じ型にしている
export type ExportSettingForm = {
  id?: number;
  name: string;
  description: string;
  exportType: ExportSdsesType;
  exportFileFormat: string;
  exportFormat: string;
  exportCharacterCode: string;
  exportFrequency: ExportFrequency; // 頻度
  exportDatePattern?: ExportDatePattern; // 日付
  exportDayOfWeek?: ExportDayOfWeek; // 曜日
  exportTime: string; // 0:00~23:00
};

const m = defineMessages({
  createTitle: '定期エクスポート設定の新規作成',
  editTitle: '定期エクスポート設定の編集',
  requiredMessage: '{target}を指定してください',
  createButton: '作成する',
  editButton: '更新する',
});

const props = defineProps<{
  isOpen: boolean;
  exportSettingId?: number;

  operations: ExportOperations;
}>();

const emits = defineEmits<{
  (e: 'onClose'): void;
}>();

const name = ref('');
const description = ref('');
const exportType = ref<ExportSdsesType>('normal');
const exportFileFormat = ref();
const exportFormat = ref();
const exportCharacterCode = ref('shift-jis');
const exportFrequency = ref('daily');
const exportTime = ref('0:00');

const selectableCharacterCode = ref(false);
// const isDialogOpen = ref<boolean>(props.isOpen);
const isSubmitting = ref<boolean>(false);

const { generateInactiveMessage } = useCompanyFeatureComposable();

const resetForm = () => {
  name.value = '';
  description.value = '';
  exportType.value = 'normal';
  exportFileFormat.value = undefined;
  exportFormat.value = undefined;
  exportCharacterCode.value = 'shift-jis';
  exportFrequency.value = 'daily';
  exportTime.value = '0:00';
  selectableCharacterCode.value = false;
};

const limit20 = (value: string): boolean | string => {
  return value.length < 20 || '20文字以内で入力してください';
};
const limit100 = (value: string): boolean | string => {
  return value.length < 100 || '100文字以内で入力してください';
};

const validateForm = (): string | null => {
  if (!name.value) {
    return $t(m.requiredMessage, { target: sharedMessages.name }).toString(); //'名前を指定してください';  // Name is requried
  }
  if (!exportType.value) {
    return $t(m.requiredMessage, { target: messages.exportType }).toString();
  }
  if (!exportFileFormat.value) {
    return $t(m.requiredMessage, {
      target: messages.exportFileFormat,
    }).toString();
  }
  if (
    exportFileFormat.value !== 'Excel' &&
    exportFileFormat.value !== '標準CREATE SIMPLE 製品DB CSV' &&
    !exportFormat.value
  ) {
    return $t(m.requiredMessage, { target: messages.exportFormat }).toString();
  }
  if (exportFileFormat.value !== 'Excel' && !exportCharacterCode.value) {
    return $t(m.requiredMessage, {
      target: messages.exportCharacterCode,
    }).toString();
  }
  return null;
};

const handleCloseDialog = () => {
  emits('onClose');
  resetForm();
};

const handleChangeExportType = (value: ExportSdsesType): void => {
  if (exportType.value !== value) {
    // エクスポート種別を変更した場合はファイル形式、エクスポート形式を選択し直しにする
    exportFileFormat.value = undefined;
    exportFormat.value = undefined;
  }
  exportType.value = value;
};

const handleChangeExportFileFormat = (value: string): void => {
  if (exportFileFormat.value !== value) {
    // ファイル形式を変更した場合は、エクスポート形式を選択し直しにする
    exportFormat.value = undefined;
  }
  exportFileFormat.value = value;
  selectableCharacterCode.value =
    props.operations[exportType.value]?.find(
      (value) => value.name === exportFileFormat.value
    )?.selectable_character_code ?? false;
};

const handleChangeExportFormat = (value: string): void => {
  exportFormat.value = value;
};

const handleChangeExportCharacterCode = (
  value: ExportSdsesCharacterCode
): void => {
  exportCharacterCode.value = value;
};

const handleSubmit = async () => {
  const errorMessage = validateForm();

  if (errorMessage) {
    commitAddNotification(store, {
      messageKey: errorMessage,
      color: 'error',
    });
    return;
  }

  isSubmitting.value = true;
  try {
    // TODO: 登録・更新処理の呼び出し
    // let params = { ...convertFilterParamsToRequest(props.currentFilterParams) };
    // params.keyword_list = props.keywordList;
    // const response = await exportSdses(
    //   props.selectedSdses,
    //   params,
    //   props.isSelectedWholeSdses
    // );
    // if (response?.data) {
    //   commitAddNotification(store, {
    //     messageKey: m.exportSuccess,
    //     color: 'success',
    //   });
    //   emits('successSubmitExportAction');
    // }
  } catch (e) {
    console.error(e);
    return;
  } finally {
    isSubmitting.value = false;
  }
  handleCloseDialog();
};

// watch(
//   () => props.isOpen,
//   (isOpen) => {
//     isDialogOpen.value = isOpen;
//   }
// );

onMounted(async (): Promise<void> => {
  if (props.exportSettingId) {
    // TODO: exportSettingIdがあればフォームに設定する情報を取得する
    // const ret = await doFetchExportSettingDetail(props.exportSettingId);
    // form.value = {};
  } else {
    resetForm();
  }
});
</script>

<style lang="scss">
@import './PeriodicExportFormDialog.scss';
</style>
