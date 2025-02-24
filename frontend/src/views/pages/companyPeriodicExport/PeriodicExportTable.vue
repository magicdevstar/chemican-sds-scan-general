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
            :class="{ hovered: highlightRow === exportSetting.id }"
            @mouseover="highlightRow = exportSetting.id"
            @mouseleave="highlightRow = 0"
          >
            <td class="first-two-cols">{{ exportSetting.name }}</td>
            <td class="first-two-cols">{{ exportSetting.description }}</td>
            <td class="first-two-cols">{{ exportSetting.exportType }}</td>
            <td class="first-two-cols">{{ exportSetting.exportFileFormat }}</td>
            <td class="first-two-cols">{{ exportSetting.exportFormat }}</td>
            <td class="first-two-cols">
              {{ exportSetting.exportCharacterCode }}
            </td>
            <td class="first-two-cols">{{ exportSetting.createdBy }}</td>
            <td class="first-two-cols">
              {{ formatToDate(exportSetting.createdAt) }}
            </td>
            <td class="first-two-cols">
              {{ formatToDate(exportSetting.exportDate) }}
            </td>
            <td class="first-two-cols">
              {{ formatToDate(exportSetting.lastExecutionDate) }}
            </td>
            <td class="first-two-cols">
              {{ formatToDate(exportSetting.nextScheduleDate) }}
            </td>
            <div class="hover-buttons-overlay">
              <div class="row-buttons">
                <template v-if="!exportSetting.enabled">
                  <button
                    class="action-btn red-btn"
                    @click.stop="showDeleteDialog(exportSetting)"
                  >
                    {{ $t(m.deleteUserAction) }}
                  </button>
                </template>
                <template v-else>
                  <button
                    class="action-btn green-btn"
                    @click.stop="showUpdateModal(exportSetting)"
                  >
                    {{ $t(m.editingUserInfo) }}
                  </button>
                  <button
                    class="action-btn red-btn"
                    @click.stop="showDeleteDialog(exportSetting)"
                  >
                    {{ $t(m.deleteUserAction) }}
                  </button>
                </template>
              </div>
            </div>
          </tr>
        </template>
      </tbody>
      <template #[`item.action`]="{ item }">
        <v-dialog v-model="item.dialog" width="500">
          <template #activator="dialogActivator">
            <v-tooltip bottom>
              <template #activator="tooltipActivator">
                <v-btn
                  class="ma-2"
                  icon
                  x-small
                  color="error"
                  v-bind="{
                    ...tooltipActivator.attrs,
                    ...dialogActivator.attrs,
                  }"
                  v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                >
                  <v-icon>mdi-delete</v-icon>
                </v-btn>
              </template>
              <span>この企業を削除</span>
            </v-tooltip>
          </template>

          <v-card>
            <v-card-title class="text-h5 lighten-2">
              この企業を削除しますか？
            </v-card-title>
            <v-card-text>
              企業名: {{ item.name }}<br />
              <br />
              この操作は取り消すことができません
            </v-card-text>
            <v-divider></v-divider>
            <v-card-actions>
              <v-btn color="error" text @click="deleleExportSetting(item.id)">
                削除する
              </v-btn>
              <v-spacer></v-spacer>
              <v-btn color="primary" text @click="closeDeleteModal">
                キャンセル
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-dialog>
      </template>
    </v-simple-table>
    <!-- TODO: Modal or Dialog -->
  </div>
</template>

<script setup lang="ts">
import { PropType, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { store } from '@/store/index';
import { formatToDate } from '@/utils/datetime';
import { usePermissionComposable } from '@/composables/usePermission';
import {
  CompanyPeriodicExportSettingDetail,
  CompanyPeriodicExportSettingSummary,
} from '@/interfaces/api/general/company';
import sharedMessages from '@/lib/shared-messages';
import messages from './messages';

const m = defineMessages({
  editingUserInfo: 'ユーザー情報の編集',
  deleteUserAction: 'ユーザーの削除',
});

defineProps({
  exportSettings: {
    type: Array as PropType<CompanyPeriodicExportSettingSummary[]>,
    required: true,
    default: () => [],
  },
});
const emits = defineEmits<{
  (
    e: 'updateExportSetting',
    exportSetting: CompanyPeriodicExportSettingDetail
  ): void;
  (e: 'deleleExportSetting', id: number): void;
}>();

const target = ref<CompanyPeriodicExportSettingSummary | null>(null);
const highlightRow = ref(0);
const isOpenUpdateModal = ref(false);
const isOpenDeleteModal = ref(false);

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

// TODO: formに変える
const updateExportSetting = (e: CompanyPeriodicExportSettingDetail) => {
  emits('updateExportSetting', e);
};

const deleleExportSetting = async (e: number) => {
  emits('deleleExportSetting', e);
};

const showUpdateModal = (
  exportSetting: CompanyPeriodicExportSettingSummary
) => {
  isOpenUpdateModal.value = true;
  target.value = { ...exportSetting }; // TODO: そもそもこの値自体を変更するコードが良くないので、そのまま入れれるように実装する
};

const closeUpdateModal = () => {
  isOpenUpdateModal.value = false;
};

const showDeleteDialog = (
  exportSetting: CompanyPeriodicExportSettingSummary
) => {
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
