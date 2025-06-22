<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left">{{ $t(sharedMessages.name) }}</th>
          <th class="text-left">{{ $t(sharedMessages.description) }}</th>
          <th class="text-left">{{ $t(sharedMessages.exportType) }}</th>
          <th class="text-left">{{ $t(sharedMessages.fileFormat) }}</th>
          <th class="text-left">{{ $t(sharedMessages.exportFormat) }}</th>
          <th class="text-left">
            {{ $t(sharedMessages.exportCharacterCode) }}
          </th>
          <th class="text-left">{{ $t(sharedMessages.creator) }}</th>
          <th class="text-left">{{ $t(sharedMessages.creationDate) }}</th>
          <th class="text-left">{{ $t(sharedMessages.periodicExportDate) }}</th>
          <th class="text-left">{{ $t(sharedMessages.lastExecutionDate) }}</th>
          <th class="text-left">{{ $t(sharedMessages.nextScheduleDate) }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-if="exportSettings.length === 0">
          <td colspan="11" class="text-center">
            {{ $t(sharedMessages.noDataText) }}
          </td>
        </tr>
        <template v-else>
          <tr
            v-for="exportSetting in exportSettings"
            :key="exportSetting.id"
            :class="[
              $style.hoverRow,
              !exportSetting.enabled && $style.disabled,
              exportSetting.enabled &&
                currentUser.uuid !== exportSetting.created_user_id &&
                $style.readonly,
            ]"
            @mouseover="highlightRow = exportSetting.id"
            @mouseleave="highlightRow = 0"
          >
            <td>{{ exportSetting.name }}</td>
            <td>{{ exportSetting.description }}</td>
            <td>
              {{ getExportTypeString(exportSetting.export_type) }}
            </td>
            <td>
              {{ exportSetting.export_file_format }}
            </td>
            <td>{{ exportSetting.export_format }}</td>
            <td>
              {{
                getExportCharacterCodeString(
                  exportSetting.export_character_code
                )
              }}
            </td>
            <td>{{ exportSetting.created_by }}</td>
            <td>
              {{ formatToDate(exportSetting.created_at) }}
            </td>
            <td>
              {{
                getExportDateString(
                  exportSetting.export_time,
                  exportSetting.export_frequency,
                  exportSetting.export_date_pattern,
                  exportSetting.export_day_of_week
                )
              }}
            </td>
            <td>
              {{
                exportSetting.last_execute_at &&
                formatToDateTime(exportSetting.last_execute_at)
              }}
            </td>
            <td>
              {{
                exportSetting.next_execute_at &&
                formatToDateTime(exportSetting.next_execute_at, { zone: 'UTC' })
              }}
            </td>
            <div :class="$style.hoverButtonsOverlay">
              <template v-if="!exportSetting.enabled">
                <div :class="$style.overlayContainer">
                  <div :class="$style.alertMessageContainer">
                    <v-icon :class="$style.alertIcon" color="error"
                      >mdi-alert-outline</v-icon
                    >
                    <span :class="$style.alertMessage">
                      {{ $t(m.disabledMessage) }}</span
                    >
                  </div>
                  <button
                    :class="[$style.actionBtn, $style.redBtn]"
                    @click.stop="showDeleteDialog(exportSetting)"
                  >
                    {{ $t(sharedMessages.deletePeriodicExportSetting) }}
                  </button>
                </div>
              </template>
              <template
                v-else-if="currentUser.uuid === exportSetting.created_user_id"
              >
                <div :class="$style.rowButtons">
                  <button
                    :class="[$style.actionBtn, $style.greenBtn]"
                    @click.stop="showUpdateModal(exportSetting)"
                  >
                    {{ $t(sharedMessages.editPeriodicExportSetting) }}
                  </button>
                  <button
                    :class="[$style.actionBtn, $style.redBtn]"
                    @click.stop="showDeleteDialog(exportSetting)"
                  >
                    {{ $t(sharedMessages.deletePeriodicExportSetting) }}
                  </button>
                </div>
              </template>
            </div>
          </tr>
        </template>
      </tbody>
    </v-simple-table>
    <PeriodicExportFormDialog
      :is-open="isOpenUpdateModal"
      :export-setting-detail="editTarget"
      :operations="exportOperations"
      :sendable-users="sendableUsers"
      @update="updateExportSetting"
      @onClose="closeUpdateModal"
    />
    <PeriodicExportDeleteDialog
      v-model="isOpenDeleteModal"
      :export-setting="deleteTarget"
      @delete="deleleExportSetting"
    />
  </div>
</template>

<script setup lang="ts">
import { onMounted, PropType, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { formatToDate, formatToDateTime } from '@/utils/datetime';
import {
  GetCompanyPeriodicExportSetting,
  GetCompanyPeriodicExportSettingDetail,
  GetSendableCompanyUser,
} from '@/interfaces/api/general/company';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';
import {
  readAssertedCompanyId,
  readUserLocale,
  readAssertedUserProfile,
} from '@/store/main/getters';
import { store } from '@/store/index';
import PeriodicExportFormDialog, {
  ExportSettingForm,
} from '@/views/pages/companyPeriodicExport/PeriodicExportFormDialog.vue';
import PeriodicExportDeleteDialog from '@/views/pages/companyPeriodicExport/PeriodicExportDeleteDialog.vue';
import { useSdsesExport } from '@/composables/useSdsesExport';
import { AxiosResponse } from 'axios';
import {
  dispatchGetCompanyPeriodicExportSettingDetail,
  dispatchGetSendableCompanyUsers,
} from '@/store/main/actionsMain';
import { datePatterns, dayOfWeeks } from './constants';
import { commitAddNotification } from '@/store/main/mutations';

const m = defineMessages({
  disabledMessage:
    '受信者に変更があったため、この定期エクスポートは無効化されています。',
});

defineProps({
  exportSettings: {
    type: Array as PropType<GetCompanyPeriodicExportSetting[]>,
    required: true,
    default: () => [],
  },
});
const emits = defineEmits<{
  (e: 'updateExportSetting', form: ExportSettingForm): void;
  (
    e: 'deleleExportSetting',
    exportSetting: GetCompanyPeriodicExportSetting | undefined
  ): void;
}>();

const $t = i18n.t.bind(i18n);
const sendableUsers = ref<GetSendableCompanyUser[]>([]);
const editTarget = ref<GetCompanyPeriodicExportSettingDetail>();
const deleteTarget = ref<GetCompanyPeriodicExportSetting>();
const highlightRow = ref(0);
const isOpenUpdateModal = ref(false);
const isOpenDeleteModal = ref(false);
const companyId = readAssertedCompanyId(store);
const currentUser = readAssertedUserProfile(store);
const { exportOperations, fetchCompanyExportOperations } = useSdsesExport();

const updateExportSetting = (form: ExportSettingForm) => {
  emits('updateExportSetting', form);
};

// エクスポート種別の文字列取得
const getExportTypeString = (exportType: string): string => {
  switch (exportType) {
    case 'normal':
      return $t(sharedMessages.default).toString();
    case 'custom':
      return $t(sharedMessages.custom).toString();
    default:
      return '';
  }
};
// エクスポート文字コードの文字列取得
const getExportCharacterCodeString = (
  exportCharacterCode: string | undefined
): string => {
  switch (exportCharacterCode) {
    case 'shift-jis':
      return 'Shift-JIS';
    case 'utf-8':
      return 'UTF-8';
    default:
      return '';
  }
};

const weekdayMap = new Map<string, string>();
const weekdayStrings = $t(sharedMessages.weekdayFullSundayToSaturday)
  .toString()
  .split(',');
dayOfWeeks.forEach((day, index) => {
  weekdayMap.set(day, weekdayStrings[index]);
});
const getWeekdayFullString = (exportDayOfWeek: string): string => {
  return weekdayMap.get(exportDayOfWeek) || '';
};

const datePatternMap = new Map<string, string>();
const datePatternStrings = $t(sharedMessages.exportDatePatternList)
  .toString()
  .split(',');
datePatterns.forEach((day, index) => {
  datePatternMap.set(day, datePatternStrings[index]);
});
const getDatePatternString = (exportDatePattern: string): string => {
  return datePatternMap.get(exportDatePattern) || '';
};

// 定期エクスポート日時の文字列取得
const getExportDateString = (
  exportTime: string,
  exportFrequency: string,
  exportDatePattern: string | undefined,
  exportDayOfWeek: string | undefined
): string => {
  const locale = readUserLocale(store);

  if (locale === 'en-US') {
    switch (exportFrequency) {
      case 'daily':
        return `Every ${exportTime}`;
      case 'weekly':
        return exportDayOfWeek
          ? `Every ${getWeekdayFullString(exportDayOfWeek)} ${exportTime}`
          : '';
      case 'monthly':
        return exportDatePattern
          ? `Every ${getDatePatternString(exportDatePattern)} ${exportTime}`
          : '';
      default:
        return '';
    }
  } else {
    switch (exportFrequency) {
      case 'daily':
        return `毎日 ${exportTime}`;
      case 'weekly':
        return exportDayOfWeek
          ? `毎週${getWeekdayFullString(exportDayOfWeek)} ${exportTime}`
          : '';
      case 'monthly':
        return exportDatePattern
          ? `毎月${getDatePatternString(exportDatePattern)} ${exportTime}`
          : '';
      default:
        return '';
    }
  }
};

const deleleExportSetting = async (
  e: GetCompanyPeriodicExportSetting | undefined
) => {
  emits('deleleExportSetting', e);
  deleteTarget.value = undefined;
};

const showUpdateModal = async (
  exportSetting: GetCompanyPeriodicExportSetting
) => {
  try {
    const response: AxiosResponse<GetCompanyPeriodicExportSettingDetail> =
      await dispatchGetCompanyPeriodicExportSettingDetail(store, {
        companyId,
        settingId: exportSetting.id,
      });
    if (response?.data) {
      editTarget.value = response.data;
    }
    isOpenUpdateModal.value = true;
  } catch (e) {
    console.error(e);
    commitAddNotification(store, {
      messageKey: sharedMessages.genericError,
      color: 'error',
    });
  }
};

const closeUpdateModal = () => {
  isOpenUpdateModal.value = false;
  editTarget.value = undefined;
};

const showDeleteDialog = (exportSetting: GetCompanyPeriodicExportSetting) => {
  isOpenDeleteModal.value = true;
  deleteTarget.value = { ...exportSetting };
};

const fetchSendableCompanyUsers = async (companyId: string) => {
  const response: AxiosResponse<GetSendableCompanyUser[]> =
    await dispatchGetSendableCompanyUsers(store, {
      companyId,
    });
  if (response?.data) {
    sendableUsers.value = response.data;
  }
};

onMounted(async () => {
  await Promise.all([
    fetchCompanyExportOperations(companyId),
    fetchSendableCompanyUsers(companyId),
  ]);
});
</script>

<style module lang="scss">
@import './PeriodicExportTable.modules.scss';
</style>
