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
            @mouseover="highlightRow = exportSetting.id"
            @mouseleave="highlightRow = 0"
          >
            <td class="first-two-cols">{{ exportSetting.name }}</td>
            <td class="first-two-cols">{{ exportSetting.description }}</td>
            <td class="first-two-cols">
              {{ getExportTypeString(exportSetting.export_type) }}
            </td>
            <td class="first-two-cols">
              {{ exportSetting.export_file_format }}
            </td>
            <td class="first-two-cols">{{ exportSetting.export_format }}</td>
            <td class="first-two-cols">
              {{
                getExportCharacterCodeString(
                  exportSetting.export_character_code
                )
              }}
            </td>
            <td class="first-two-cols">{{ exportSetting.created_by }}</td>
            <td class="first-two-cols">
              {{ formatToDate(exportSetting.created_at) }}
            </td>
            <td class="first-two-cols">
              {{
                getExportDateString(
                  exportSetting.export_time,
                  exportSetting.export_frequency,
                  exportSetting.export_date_pattern,
                  exportSetting.export_day_of_week
                )
              }}
            </td>
            <td class="first-two-cols">
              {{
                exportSetting.last_execute_at &&
                formatToDateTime(exportSetting.last_execute_at, { zone: 'UTC' })
              }}
            </td>
            <td class="first-two-cols">
              {{
                exportSetting.next_execute_at &&
                formatToDateTime(exportSetting.next_execute_at, { zone: 'UTC' })
              }}
            </td>
            <div class="hover-buttons-overlay">
              <div class="row-buttons">
                <template v-if="!exportSetting.enabled">
                  <button
                    class="action-btn red-btn"
                    @click.stop="showDeleteDialog(exportSetting)"
                  >
                    {{ $t(m.deletePeriodicExportSetting) }}
                  </button>
                </template>
                <template v-else>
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
                </template>
              </div>
            </div>
          </tr>
        </template>
      </tbody>
    </v-simple-table>
    <PeriodicExportFormDialog
      :is-open="isOpenUpdateModal"
      :operations="exportOperations"
      @update="updateExportSetting"
      @onClose="closeUpdateModal"
    />
    <PeriodicExportDeleteDialog
      v-model="isOpenDeleteModal"
      :exportSetting="target"
      @delete="deleleExportSetting"
    />
  </div>
</template>

<script setup lang="ts">
import { PropType, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { formatToDate, formatToDateTime } from '@/utils/datetime';
import { GetCompanyPeriodicExportSetting } from '@/interfaces/api/general/company';
import sharedMessages from '@/lib/shared-messages';
import messages from './messages';
import { i18n } from '@/plugins/vue-i18n';
import { readUserLocale } from '@/store/main/getters';
import { store } from '@/store/index';
import PeriodicExportFormDialog, {
  ExportSettingForm,
} from '@/views/pages/companyPeriodicExport/PeriodicExportFormDialog.vue';
import PeriodicExportDeleteDialog from '@/views/pages/companyPeriodicExport/PeriodicExportDeleteDialog.vue';
import { useSdsesExport } from '@/composables/useSdsesExport';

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
    exportSetting: GetCompanyPeriodicExportSetting | null
  ): void;
}>();

const tc = i18n.tc.bind(i18n);
const target = ref<GetCompanyPeriodicExportSetting | null>(null);
const highlightRow = ref(0);
const isOpenUpdateModal = ref(false);
const isOpenDeleteModal = ref(false);
// MEMO: 親コンポーネントでfetchしているので、このコンポーネントでfetchはしない（してもいいが無駄）
const { exportOperations } = useSdsesExport();

const updateExportSetting = (form: ExportSettingForm) => {
  emits('updateExportSetting', form);
};

// エクスポート種別の文字列取得
const getExportTypeString = (exportType: string): string => {
  switch (exportType) {
    case 'normal':
      return tc(messages.exportTypeNormal);
    case 'custom':
      return tc(messages.exportTypeCustom);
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
      return tc(messages.sundayFull);
    case 'monday':
      return tc(messages.mondayFull);
    case 'tuesday':
      return tc(messages.tuesdayFull);
    case 'wednesday':
      return tc(messages.wednesdayFull);
    case 'thursday':
      return tc(messages.thursdayFull);
    case 'friday':
      return tc(messages.fridayFull);
    case 'saturday':
      return tc(messages.saturdayFull);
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
      return `${exportDatePattern}${tc(messages.datePostfix)}`;
    case 'end':
      return tc(messages.lastDay);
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
  e: GetCompanyPeriodicExportSetting | null
) => {
  emits('deleleExportSetting', e);
};

const showUpdateModal = (exportSetting: GetCompanyPeriodicExportSetting) => {
  isOpenUpdateModal.value = true;
  target.value = { ...exportSetting }; // TODO: そもそもこの値自体を変更するコードが良くないので、そのまま入れれるように実装する
};

const closeUpdateModal = () => {
  isOpenUpdateModal.value = false;
};

const showDeleteDialog = (exportSetting: GetCompanyPeriodicExportSetting) => {
  isOpenDeleteModal.value = true;
  target.value = { ...exportSetting }; // TODO
};

const closeDeleteModal = () => {
  isOpenDeleteModal.value = false;
};
</script>

<style lang="scss">
@import './PeriodicExportTable.scss';
</style>
