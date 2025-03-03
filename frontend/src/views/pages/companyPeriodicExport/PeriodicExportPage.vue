<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div v-if="role !== RoleId.USER_ADMIN.value">
      管理者でないため表示できません
    </div>
    <div v-else class="d-flex flex-row align-center">
      <PeriodicExportFormDialog
        :is-open="isOpenCreateDialog"
        :operations="exportOperations"
        @onClose="closeCreateDialog"
      />
      <v-btn
        class="ml-5 custom-form-item"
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
  CompanyPeriodicExportSettingDetail,
  CompanyPeriodicExportSettingSummary,
} from '@/interfaces/api/general/company';
import PeriodicExportFormDialog from '@/views/pages/companyPeriodicExport/PeriodicExportFormDialog.vue';
import PeriodicExportTable from '@/views/pages/companyPeriodicExport/PeriodicExportTable.vue';
import { useSdsesExport } from '@/composables/useSdsesExport';
import { readCompanyId } from '@/store/main/getters';

const MAX_SETTINGS = 10; // 有効な定期エクスポート設定の上限数

const m = defineMessages({
  createLabel: '定期エクスポートを新規作成する',
});

const { exportOperations, fetchCompanyExportOperations } = useSdsesExport();
// const exportOperations = ref<ExportOperations>({ normal: [] }); // TODO
const isOpenCreateDialog = ref(false);
const exportSettings = ref<CompanyPeriodicExportSettingSummary[]>([]); // TODO: useに移動
const role = readUserProfile(store).role.id;
// const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
// const isValidForm = ref<boolean>(false);

const showCreateDialog = () => {
  isOpenCreateDialog.value = true;
};

const closeCreateDialog = () => {
  isOpenCreateDialog.value = false;
};

const isLimitSettings = (
  settings: CompanyPeriodicExportSettingSummary[]
): boolean => {
  return settings.filter((v) => v.enabled).length >= MAX_SETTINGS;
};

// TODO: useに移動
const updateExportSetting = (e: CompanyPeriodicExportSettingDetail) => {
  // TODO
  console.log('test');
};
// TODO: useに移動
const deleleExportSetting = (id: number) => {
  // TODO
  console.log('test');
};

onMounted(async () => {
  // TODO: ダイアログ表示用の情報を取得（operationsの取得
  await Promise.all([fetchCompanyExportOperations(readCompanyId(store))]);
});
</script>
