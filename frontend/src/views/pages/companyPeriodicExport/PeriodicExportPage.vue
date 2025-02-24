<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div v-if="role !== RoleId.USER_ADMIN.value">
      管理者でないため表示できません
    </div>
    <div v-else class="d-flex flex-row align-center">
      <v-btn
        class="ml-5 custom-form-item"
        outlined
        color="primary"
        @click="isOpenCreateModal = true"
      >
        <v-icon left>mdi-plus</v-icon>
        {{ $t(m.createLabel) }}
      </v-btn>
      <v-spacer />
    </div>

    <div class="d-flex flex-column">
      <PeriodicExportTable
        :exportSettings.sync="exportSettings"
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
import { CompanyPeriodicExportSettingDetail } from '@/interfaces/api/general/company';
import PeriodicExportTable from '@/views/pages/companyPeriodicExport/PeriodicExportTable.vue';

const m = defineMessages({
  createLabel: '定期エクスポートを新規作成する',
});

const isOpenCreateModal = ref(false);
const exportSettings = ref([]); // TODO: useに移動

const role = readUserProfile(store).role.id;
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
// const dialog = ref<boolean>(false);
// const isValidForm = ref<boolean>(false);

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

onMounted(async () => {});
</script>
