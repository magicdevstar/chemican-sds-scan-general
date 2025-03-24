<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left">{{ $t(sharedMessages.name) }}</th>
          <th class="text-left">{{ $t(sharedMessages.description) }}</th>
          <th class="text-left">{{ $t(messages.exportType) }}</th>
          <th class="text-left">{{ $t(messages.exportFileFormat) }}</th>
          <th class="text-left">{{ $t(messages.exportFormat) }}</th>
          <th class="text-left">{{ $t(messages.exportCharacterCode) }}</th>
          <th class="text-left">{{ $t(sharedMessages.creator) }}</th>
          <th class="text-left">{{ $t(sharedMessages.creationDate) }}</th>
          <th class="text-left">{{ $t(messages.exportDate) }}</th>
          <th class="text-left">{{ $t(messages.lastExecutionDate) }}</th>
          <th class="text-left">{{ $t(messages.nextScheduleDate) }}</th>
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
            class="hover-row"
            :class="{ disabled: !exportSetting.enabled }"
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
                formatToDateTime(exportSetting.last_execute_at, { zone: 'UTC' })
              }}
            </td>
            <td>
              {{
                exportSetting.next_execute_at &&
                formatToDateTime(exportSetting.next_execute_at, { zone: 'UTC' })
              }}
            </td>
            <div class="hover-buttons-overlay">
              <template v-if="!exportSetting.enabled">
                <div class="overlay-container">
                  <div class="alert-message-container">
                    <img
                      class="alert-icon"
                      src="/img/icons/icon_alert.svg"
                      width="24"
                      height="24"
                    />
                    <span class="alert-message"
                      >作成者が削除されたため、この定期エクスポートは無効化されています。</span
                    >
                  </div>
                  <button
                    class="action-btn red-btn"
                    @click.stop="showDeleteDialog(exportSetting)"
                  >
                    {{ $t(m.deletePeriodicExportSetting) }}
                  </button>
                </div>
              </template>
              <template v-else>
                <div class="row-buttons">
                  <button
                    class="action-btn green-btn"
                    @click.stop="showUpdateModal(exportSetting)"
                  >
                    {{ $t(m.editPeriodicExportSetting) }}
                  </button>
                  <button
                    class="action-btn red-btn"
                    @click.stop="showDeleteDialog(exportSetting)"
                  >
                    {{ $t(m.deletePeriodicExportSetting) }}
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
      :exportSetting="deleteTarget"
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
import messages from './messages';
import { i18n } from '@/plugins/vue-i18n';
import { readCompanyId, readUserLocale } from '@/store/main/getters';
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

const m = defineMessages({
  editPeriodicExportSetting: '定期エクスポートの編集',
  deletePeriodicExportSetting: '定期エクスポートの削除',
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
const companyId = readCompanyId(store);
const { exportOperations, fetchCompanyExportOperations } = useSdsesExport();

const updateExportSetting = (form: ExportSettingForm) => {
  emits('updateExportSetting', form);
};

// エクスポート種別の文字列取得
const getExportTypeString = (exportType: string): string => {
  switch (exportType) {
    case 'normal':
      return $t(messages.exportTypeNormal).toString();
    case 'custom':
      return $t(messages.exportTypeCustom).toString();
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
const getWeekdayFullString = (exportDayOfWeek: string): string => {
  switch (exportDayOfWeek) {
    case 'sunday':
      return $t(messages.sundayFull).toString();
    case 'monday':
      return $t(messages.mondayFull).toString();
    case 'tuesday':
      return $t(messages.tuesdayFull).toString();
    case 'wednesday':
      return $t(messages.wednesdayFull).toString();
    case 'thursday':
      return $t(messages.thursdayFull).toString();
    case 'friday':
      return $t(messages.fridayFull).toString();
    case 'saturday':
      return $t(messages.saturdayFull).toString();
    default:
      return '';
  }
};
const getDatePatternString = (exportDatePattern: string): string => {
  switch (exportDatePattern) {
    case '1':
    case '5':
    case '10':
    case '15':
    case '20':
    case '25':
      return `${exportDatePattern}${$t(messages.datePostfix)}`;
    case 'end':
      return $t(messages.lastDay).toString();
    default:
      return '';
  }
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
  isOpenUpdateModal.value = true;

  const response: AxiosResponse<GetCompanyPeriodicExportSettingDetail> =
    await dispatchGetCompanyPeriodicExportSettingDetail(store, {
      companyId,
      settingId: exportSetting.id,
    });
  if (response?.data) {
    editTarget.value = response.data;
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

<style lang="scss">
@import './PeriodicExportTable.scss';
</style>
