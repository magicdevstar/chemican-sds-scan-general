<template>
  <v-dialog
    :value="isOpen"
    ::class="$style.dialogContainer"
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
      <v-card-title :class="$style.header">
        <span :class="$style.headerTitle">
          {{
            props.exportSettingDetail
              ? $t(sharedMessages.editPeriodicExportSetting)
              : $t(m.createTitle)
          }}
        </span>
      </v-card-title>

      <v-card-text :class="$style.contents">
        <v-form ref="formRef" :class="$style.exportForm">
          <div class="mb-n6">
            <v-text-field
              v-model="name"
              :rules="[required, isValidLength(MAX_NAME_LENGTH)]"
              :label="$t(sharedMessages.name)"
              name="name"
              type="text"
              outlined
            />
            <v-text-field
              v-model="description"
              :rules="[isValidLength(MAX_DESCRIPTION_LENGTH)]"
              :label="$t(sharedMessages.description)"
              name="description"
              type="text"
              outlined
            />
          </div>
          <div :class="$style.exportSettings">
            <div :class="$style.selectableCard">
              <p class="mb-2">{{ $t(sharedMessages.exportType) }}</p>
              <v-radio-group
                :value="exportType"
                class="mt-0"
                @change="handleChangeExportType"
              >
                <v-radio
                  :active-class="$style.selected"
                  value="normal"
                  :label="$t(sharedMessages.default)"
                ></v-radio>
                <div :class="$style.exportCustom">
                  <v-radio
                    :disabled="!operations.custom"
                    :active-class="$style.selected"
                    value="custom"
                    :label="$t(sharedMessages.custom)"
                  ></v-radio>
                  <v-tooltip v-if="!operations.custom" right>
                    <template #activator="{ on, attrs }">
                      <img
                        v-bind="attrs"
                        :class="$style.helpIcon"
                        src="/img/icons/icon_help.svg"
                        :alt="$t(sharedMessages.whatIsCustom)"
                        width="30"
                        height="30"
                        v-on="on"
                      />
                    </template>
                    <span :class="$style.tooltipMessage">
                      {{
                        generateInactiveMessage(
                          $tc(sharedMessages.dataFormatCustomization)
                        )
                      }}
                    </span>
                  </v-tooltip>
                </div>
              </v-radio-group>
            </div>
            <template v-if="exportType === 'normal'">
              <div :class="$style.selectableCard">
                <p class="mb-2">{{ $t(sharedMessages.fileFormat) }}</p>
                <v-radio-group
                  :value="exportFileFormat"
                  class="mt-0"
                  @change="handleChangeExportFileFormat"
                >
                  <v-radio
                    v-for="(operation, i) in operations.normal"
                    :key="i"
                    :active-class="$style.selected"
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
                :class="$style.selectableCard"
              >
                <p class="mb-2">{{ $t(sharedMessages.exportFormat) }}</p>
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
                    :active-class="$style.selected"
                    :value="format"
                    :label="format"
                  ></v-radio>
                </v-radio-group>
              </div>
            </template>
            <template v-if="exportType === 'custom' && operations.custom">
              <div :class="$style.selectableCard">
                <p class="mb-2">{{ $t(sharedMessages.fileFormat) }}</p>
                <v-radio-group
                  :value="exportFileFormat"
                  class="mt-0"
                  @change="handleChangeExportFileFormat"
                >
                  <v-radio
                    v-for="(operation, i) in operations.custom"
                    :key="i"
                    :active-class="$style.selected"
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
                :class="$style.selectableCard"
              >
                <p class="mb-2">{{ $t(sharedMessages.exportFormat) }}</p>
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
                    :active-class="$style.selected"
                    :value="format"
                    :label="format"
                  ></v-radio>
                </v-radio-group>
              </div>
            </template>
            <div
              v-if="exportFileFormat && selectableCharacterCode"
              :class="$style.selectableCard"
            >
              <p class="mb-2">{{ $t(sharedMessages.exportCharacterCode) }}</p>
              <v-radio-group
                :value="exportCharacterCode"
                class="mt-0"
                @change="handleChangeExportCharacterCode"
              >
                <v-radio
                  :active-class="$style.selected"
                  value="shift-jis"
                  :label="$t(sharedMessages.formatShiftJis)"
                ></v-radio>
                <v-radio
                  :active-class="$style.selected"
                  value="utf-8"
                  label="UTF-8"
                ></v-radio>
              </v-radio-group>
            </div>
          </div>
          <div>
            <p :class="$style.itemLabel">
              {{ $t(sharedMessages.scheduledExportDate) }}
            </p>
            <SingleSelect
              :label="$tc(sharedMessages.frequency)"
              name="frequency"
              :value="exportFrequency"
              :options="frequencyOptions"
              @change="handleChangeFrequency"
            />
            <SingleSelect
              v-show="exportFrequency === 'weekly'"
              :label="$tc(sharedMessages.weekday)"
              name="dayOfWeek"
              :value="exportDayOfWeek"
              :options="dayOfWeekOptions"
              @change="handleChangeDayOfWeek"
            />
            <SingleSelect
              v-show="exportFrequency === 'monthly'"
              :label="$tc(sharedMessages.date)"
              name="dayPattern"
              :value="exportDatePattern"
              :options="datePatternOptions"
              @change="handleChangeDayPattern"
            />
            <v-autocomplete
              v-model="exportTime"
              :class="$style.exportTime"
              :items="SELECTABLE_TIME"
              deletable-chips
              outlined
              :label="$t(sharedMessages.time)"
              clearable
            />
            <p :class="$style.caution">
              {{ $t(sharedMessages.cautionExportDate) }}
              <br />
              {{ $t(sharedMessages.cautionExportTiming) }}
            </p>
          </div>
          <div>
            <p :class="$style.itemLabel">{{ $t(sharedMessages.recipient) }}</p>
            {{ getFullName(userProfile) }}
          </div>
          <div>
            <p :class="$style.itemLabel">
              {{ $t(sharedMessages.recipientCc) }}
            </p>
            <p :class="$style.cautionCc">
              {{ $t(sharedMessages.cautionMacCc) }}
            </p>
            <v-autocomplete
              v-model="recipientCc"
              class="mt-2"
              :items="sendableUsersList"
              item-text="user_name"
              item-value="user_id"
              item-disable="disabled"
              chips
              disable-lookup
              deletable-chips
              multiple
              :placeholder="$t(sharedMessages.selectPlease)"
              @blur="searchRecipientCc = undefined"
            >
              <template #selection></template>
              <template #prepend-item>
                <v-list-item>
                  <v-list-item-content>
                    <v-text-field
                      v-model="searchRecipientCc"
                      label=""
                      placeholder="受信者を検索"
                      prepend-inner-icon="mdi-magnify"
                      hide-details="auto"
                      outlined
                      @input="updateSendableUsers"
                    ></v-text-field>
                  </v-list-item-content>
                </v-list-item>
                <v-divider class="mt-2"></v-divider>
              </template>
            </v-autocomplete>
            <v-autocomplete
              v-model="recipientCc"
              :items="sendableUsersList"
              :class="$style.sendableUsersList"
              item-text="user_name"
              item-value="user_id"
              append-icon=""
              chips
              :readonly="recipientCc.length == 0"
              deletable-chips
              multiple
              rounded
            >
              <template #item></template>
              <template #no-data></template>
            </v-autocomplete>
          </div>
        </v-form>
      </v-card-text>

      <v-divider></v-divider>

      <v-card-actions>
        <v-btn
          color="cancel"
          :class="$style.cancelButton"
          text
          @click="handleCloseDialog"
          >{{ $t(sharedMessages.cancel) }}</v-btn
        >
        <v-spacer></v-spacer>
        <v-btn
          color="primary"
          :class="$style.executeButton"
          text
          :loading="isSubmitting"
          @click="handleSubmit"
        >
          {{
            props.exportSettingDetail
              ? $t(sharedMessages.update)
              : $t(sharedMessages.create)
          }}
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue';
import store from '@/store';
import {
  ExportSdsesType,
  ExportSdsesCharacterCode,
  ExportOperations,
} from '@/composables/useSdsesExport';
import { commitAddNotification } from '@/store/main/mutations';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import { getFullName } from '@/utils/string';
import SingleSelect from '@/views/pages/companyPeriodicExport/SingleSelect.vue';
import { defineMessages } from '@/lib/i18n';
import { isValidLength, required } from '@/lib/rule';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';
import { readUserProfile } from '@/store/main/getters';
import {
  GetCompanyPeriodicExportSettingDetail,
  GetSendableCompanyUser,
} from '@/interfaces/api/general/company';
import Vue from 'vue/types/umd';
import { datePatterns, dayOfWeeks, frequencies } from './constants';

export type ExportFrequency = (typeof frequencies)[number];
export type ExportDatePattern = (typeof datePatterns)[number];
export type ExportDayOfWeek = (typeof dayOfWeeks)[number];

// MEMO: 現時点で新規と編集に差がないため同じ型にしている
export type ExportSettingForm = {
  id?: number;
  name: string;
  description: string | undefined;
  exportType: ExportSdsesType;
  exportFileFormat: string;
  exportFormat: string;
  exportCharacterCode: string;
  exportTime: string; // 0:00~23:00
  exportFrequency: ExportFrequency; // 頻度
  exportDatePattern: ExportDatePattern | undefined; // 日付
  exportDayOfWeek: ExportDayOfWeek | undefined; // 曜日
  recipientCc: string[] | undefined;
};

const props = defineProps<{
  isOpen: boolean;
  exportSettingDetail?: GetCompanyPeriodicExportSettingDetail;
  operations: ExportOperations;
  sendableUsers: GetSendableCompanyUser[];
}>();

const emits = defineEmits<{
  (e: 'create', form: ExportSettingForm): Promise<void>;
  (e: 'update', form: ExportSettingForm): Promise<void>;
  (e: 'onClose'): void;
}>();

const m = defineMessages({
  createTitle: '定期エクスポート設定の新規作成',
  requiredMessage: '{target}を指定してください',
  maxLengthWithItem: '{target}は{length}文字以内で入力してください',
  maxLimitMessageWithItem: '{target}は{count}件以内にしてください',
});
const $t = i18n.t.bind(i18n);
const userProfile = readUserProfile(store);

const frequencyOptions = [
  { label: $t(sharedMessages.everyDay).toString(), value: 'daily' },
  { label: $t(sharedMessages.everyWeek).toString(), value: 'weekly' },
  { label: $t(sharedMessages.everyMonth).toString(), value: 'monthly' },
];

const dayOfWeekOptions = $t(sharedMessages.weekdayShortSundayToSaturday)
  .toString()
  .split(',')
  .map((weekdayShort, index) => ({
    label: weekdayShort,
    value: dayOfWeeks[index],
  }));

const datePatternOptions = $t(sharedMessages.exportDatePatternList)
  .toString()
  .split(',')
  .map((date, index) => ({
    label: date,
    value: datePatterns[index],
  }));
datePatternOptions.splice(datePatterns.length - 1, 1); // 末日はまだ使わないので削除

const MAX_NAME_LENGTH = 20;
const MAX_DESCRIPTION_LENGTH = 100;
const MAX_RECIPIENT_CC = 10;
const SELECTABLE_TIME = [...Array(24)].map((_, i) => ({
  text: `${i}:00`,
  value: `${i}:00`,
}));

const name = ref('');
const description = ref('');
const exportType = ref<ExportSdsesType>('normal');
const exportFileFormat = ref();
const exportFormat = ref();
const exportCharacterCode = ref('shift-jis');
const exportTime = ref('0:00');
const exportFrequency = ref<ExportFrequency>(frequencies[0]);
const exportDayOfWeek = ref<ExportDayOfWeek>();
const exportDatePattern = ref<ExportDatePattern>();
const searchRecipientCc = ref<string>();
const recipientCc = ref<string[]>([]);
const selectableCharacterCode = ref(false);
const sendableUsersList = ref<GetSendableCompanyUser[]>([]);
const isSubmitting = ref<boolean>(false);
const formRef = ref<Vue | null>(null);

const { generateInactiveMessage } = useCompanyFeatureComposable();

const resetForm = () => {
  name.value = '';
  description.value = '';
  exportType.value = 'normal';
  exportFileFormat.value = undefined;
  exportFormat.value = undefined;
  exportCharacterCode.value = 'shift-jis';
  exportTime.value = '0:00';
  exportFrequency.value = frequencies[0];
  exportDayOfWeek.value = undefined;
  exportDatePattern.value = undefined;
  selectableCharacterCode.value = false;
  searchRecipientCc.value = undefined;
  recipientCc.value = [];
};

const convertForm = (data: GetCompanyPeriodicExportSettingDetail) => {
  name.value = data.name;
  description.value = data.description ?? '';
  exportType.value = data.export_type as ExportSdsesType;
  exportFileFormat.value = data.export_file_format;
  exportFormat.value = data.export_format;
  exportCharacterCode.value = data.export_character_code ?? 'shift-jis';
  exportTime.value = data.export_time;
  exportFrequency.value = data.export_frequency as ExportFrequency;
  exportDayOfWeek.value = data.export_day_of_week as
    | ExportDayOfWeek
    | undefined;
  exportDatePattern.value = data.export_date_pattern as
    | ExportDatePattern
    | undefined;
  selectableCharacterCode.value = false;
  selectableCharacterCode.value =
    props.operations[exportType.value]?.find(
      (value) => value.name === exportFileFormat.value
    )?.selectable_character_code ?? false;
  recipientCc.value = data.cc_user_ids ?? [];
};

const validateForm = (): string | null => {
  if (!name.value) {
    return $t(m.requiredMessage, {
      target: $t(sharedMessages.name),
    }).toString();
  } else if (name.value.length > MAX_NAME_LENGTH) {
    return $t(m.maxLengthWithItem, {
      target: $t(sharedMessages.name),
      length: MAX_NAME_LENGTH,
    }).toString();
  }

  if (description.value && description.value.length > MAX_DESCRIPTION_LENGTH) {
    return $t(m.maxLengthWithItem, {
      target: $t(sharedMessages.description),
      length: MAX_DESCRIPTION_LENGTH,
    }).toString();
  }

  if (!exportType.value) {
    return $t(m.requiredMessage, {
      target: $t(sharedMessages.exportType),
    }).toString();
  }

  if (!exportFileFormat.value) {
    return $t(m.requiredMessage, {
      target: $t(sharedMessages.fileFormat),
    }).toString();
  }
  if (
    exportFileFormat.value !== 'Excel' &&
    exportFileFormat.value !== '標準CREATE SIMPLE 製品DB CSV' &&
    !exportFormat.value
  ) {
    return $t(m.requiredMessage, {
      target: $t(sharedMessages.exportFormat),
    }).toString();
  }
  if (exportFileFormat.value !== 'Excel' && !exportCharacterCode.value) {
    return $t(m.requiredMessage, {
      target: $t(sharedMessages.exportCharacterCode),
    }).toString();
  }

  if (recipientCc.value.length > MAX_RECIPIENT_CC) {
    return $t(m.maxLimitMessageWithItem, {
      target: $t(sharedMessages.recipientCc),
      count: MAX_RECIPIENT_CC,
    }).toString();
  }

  return null;
};

const handleChangeFrequency = (value: string) => {
  // 頻度の変更ごとに初期値に戻す
  switch (value) {
    case 'daily':
      exportDayOfWeek.value = undefined;
      exportDatePattern.value = undefined;
      break;
    case 'weekly':
      exportDayOfWeek.value = 'sunday';
      exportDatePattern.value = undefined;
      break;
    case 'monthly':
      exportDayOfWeek.value = undefined;
      exportDatePattern.value = '1';
      break;
    default:
      break;
  }
  exportFrequency.value = value as ExportFrequency;
};

const handleChangeDayOfWeek = (value: string) => {
  exportDayOfWeek.value = value as ExportDayOfWeek;
};

const handleChangeDayPattern = (value: string) => {
  exportDatePattern.value = value as ExportDatePattern;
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

const updateSendableUsers = (e: string) => {
  const queryText = e.trim();
  if (queryText.length === 0) {
    sendableUsersList.value = props.sendableUsers;
    return;
  }
  sendableUsersList.value = props.sendableUsers.filter(
    (item) =>
      item.user_name
        .toLocaleLowerCase()
        .indexOf(queryText.toLocaleLowerCase()) > -1
  );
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
  if (props.exportSettingDetail) {
    // 更新
    const form: ExportSettingForm = {
      id: props.exportSettingDetail.id,
      name: name.value,
      description: description.value,
      exportType: exportType.value,
      exportFileFormat: exportFileFormat.value,
      exportFormat: exportFormat.value,
      exportCharacterCode: exportCharacterCode.value,
      exportTime: exportTime.value,
      exportFrequency: exportFrequency.value,
      exportDatePattern: exportDatePattern.value,
      exportDayOfWeek: exportDayOfWeek.value,
      recipientCc: recipientCc.value,
    };
    emits('update', form);
  } else {
    // 登録
    const form: ExportSettingForm = {
      name: name.value,
      description: description.value,
      exportType: exportType.value,
      exportFileFormat: exportFileFormat.value,
      exportFormat: exportFormat.value,
      exportCharacterCode: exportCharacterCode.value,
      exportTime: exportTime.value,
      exportFrequency: exportFrequency.value,
      exportDatePattern: exportDatePattern.value,
      exportDayOfWeek: exportDayOfWeek.value,
      recipientCc: recipientCc.value,
    };
    emits('create', form);
  }
  isSubmitting.value = false;
  handleCloseDialog();
};

watch(
  () => props.isOpen,
  () => {
    formRef.value?.$el.scrollIntoView(true);
    sendableUsersList.value = props.sendableUsers;
  }
);
watch(
  () => props.exportSettingDetail,
  (newValue, oldValue) => {
    if (!newValue) {
      resetForm();
    } else if (newValue !== oldValue) {
      convertForm(newValue);
    }
  }
);
</script>

<style module lang="scss">
@import './PeriodicExportFormDialog.modules.scss';
</style>
