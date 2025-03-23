<template>
  <div class="page-container">
    <div v-if="role !== RoleId.USER_ADMIN.value">
      {{ $t(m.pageViewPermission) }}
    </div>
    <div v-else class="d-flex flex-row align-center">
      <PeriodicExportFormDialog
        :is-open="isOpenCreateDialog"
        :operations="exportOperations"
        @create="createExportSetting"
        @onClose="closeCreateDialog"
      />
      <v-btn
        class="create-button"
        outlined
        color="primary"
        :disabled="isLimitSettings(exportSettings)"
        @click="showCreateDialog"
      >
        <v-icon left>mdi-plus</v-icon>
        {{ $t(m.createLabel) }}
      </v-btn>
      <v-spacer />
    </div>

    <div class="d-flex flex-column">
      <PeriodicExportTable
        :export-settings.sync="exportSettings"
        @updateExportSetting="updateExportSetting"
        @deleleExportSetting="deleleExportSetting"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { store } from '@/store/index';
import { RoleId } from '@/lib/enum';
import { readUserProfile } from '@/store/main/getters';
import { usePermissionComposable } from '@/composables/usePermission';
import {
  CreateCompanyPeriodicExportSettingRequest,
  GetCompanyPeriodicExportSetting,
  UpdateCompanyPeriodicExportSettingRequest,
} from '@/interfaces/api/general/company';
import PeriodicExportFormDialog, {
  ExportSettingForm,
} from '@/views/pages/companyPeriodicExport/PeriodicExportFormDialog.vue';
import PeriodicExportTable from '@/views/pages/companyPeriodicExport/PeriodicExportTable.vue';
import { useSdsesExport } from '@/composables/useSdsesExport';
import { readCompanyId } from '@/store/main/getters';
import { AxiosResponse } from 'axios';
import {
  dispatchCreateCompanyPeriodicExportSetting,
  dispatchDeleteCompanyPeriodicExportSetting,
  dispatchGetCompanyPeriodicExportSettings,
  dispatchUpdateCompanyPeriodicExportSetting,
} from '@/store/main/actionsMain';
import { commitAddNotification } from '@/store/main/mutations';

const MAX_SETTINGS = 10; // 有効な定期エクスポート設定の上限数

const m = defineMessages({
  createLabel: '定期エクスポートを新規作成する',
  createSuccess: '定期エクスポート設定を追加しました',
  pageViewPermission: '管理者でないため、このページを表示できません',
});

const { exportOperations, fetchCompanyExportOperations } = useSdsesExport();
const isOpenCreateDialog = ref(false);
const exportSettings = ref<GetCompanyPeriodicExportSetting[]>([]); // TODO: useに移動
const role = readUserProfile(store).role.id;
// const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
// const isValidForm = ref<boolean>(false);
const userProfile = readUserProfile(store);
const companyId = readCompanyId(store);

const showCreateDialog = () => {
  isOpenCreateDialog.value = true;
};

const closeCreateDialog = () => {
  isOpenCreateDialog.value = false;
};

const isLimitSettings = (
  settings: GetCompanyPeriodicExportSetting[]
): boolean => {
  return settings.filter((v) => v.enabled).length >= MAX_SETTINGS;
};

const createExportSetting = async (form: ExportSettingForm) => {
  // TODO: form値のチェック
  console.log(form);
  // TODO: 設定値の判定（Excelならコードは渡さないとか）
  const body: CreateCompanyPeriodicExportSettingRequest = {
    user_id: userProfile.uuid,
    name: form.name,
    description: form.description,
    export_type: form.exportType,
    export_file_format: form.exportFileFormat,
    export_format: form.exportFormat,
    export_character_code: form.exportCharacterCode,
    export_time: form.exportTime,
    export_frequency: form.exportFrequency,
    export_date_pattern: form.exportDatePattern,
    export_day_of_week: form.exportDayOfWeek,
    cc_user_ids: form.recipientCc?.join(','),
  };

  const response: AxiosResponse =
    await dispatchCreateCompanyPeriodicExportSetting(store, {
      companyId,
      body,
    });
  if (response?.data) {
    commitAddNotification(store, {
      messageKey: m.createSuccess,
      color: 'success',
    });
    await fetchCompanyPeriodicExportSettings(companyId);
  }
};

// TODO: useに移動
const updateExportSetting = async (form: ExportSettingForm) => {
  if (!form.id) {
    console.error('不正な呼び出し');
    return;
  }

  // TODO: 設定値の判定（Excelならコードは渡さないとか）
  const body: UpdateCompanyPeriodicExportSettingRequest = {
    name: form.name,
    description: form.description,
    export_type: form.exportType,
    export_file_format: form.exportFileFormat,
    export_format: form.exportFormat,
    export_character_code: form.exportCharacterCode,
    export_time: form.exportTime,
    export_frequency: form.exportFrequency,
    export_date_pattern: form.exportDatePattern,
    export_day_of_week: form.exportDayOfWeek,
    cc_user_ids: form.recipientCc?.join(','),
  };

  const response: AxiosResponse =
    await dispatchUpdateCompanyPeriodicExportSetting(store, {
      companyId,
      settingId: form.id,
      body,
    });
  if (response?.data) {
    commitAddNotification(store, {
      messageKey: m.createSuccess,
      color: 'success',
    });
    await fetchCompanyPeriodicExportSettings(companyId);
  }
};
// TODO: useに移動
const deleleExportSetting = async (
  exportSetting: GetCompanyPeriodicExportSetting | undefined
) => {
  if (exportSetting) {
    await dispatchDeleteCompanyPeriodicExportSetting(store, {
      companyId,
      settingId: exportSetting.id,
    });
    // TODO: レスポンス受けて処理する＆エラー処理する
    await fetchCompanyPeriodicExportSettings(companyId);
  } else {
    console.error('削除対象データが存在しない');
  }
};

const fetchCompanyPeriodicExportSettings = async (companyId: string) => {
  const response: AxiosResponse<GetCompanyPeriodicExportSetting[]> =
    await dispatchGetCompanyPeriodicExportSettings(store, {
      companyId,
    });
  if (response?.data) {
    exportSettings.value = response.data;
  }
};

onMounted(async () => {
  // ダイアログ表示用の情報を取得
  await Promise.all([
    fetchCompanyPeriodicExportSettings(companyId),
    fetchCompanyExportOperations(companyId),
  ]);
});
</script>

<style lang="scss">
.page-container {
  display: flex;
  flex-direction: column;
  max-width: 100%;
  padding: 13px 50px 50px;
}

.create-button {
  border-color: $color-divide-line !important;
  color: #067857 !important;
  background-color: #fff !important;
  font-weight: bold !important;
  margin-bottom: 20px;
}
</style>
