<template>
  <div tabindex="-1" class="v-dialog__content v-dialog__content--active">
    <transition name="bottom-sheet-transition">
      <div
        class="v-dialog v-bottom-sheet v-dialog--active v-dialog--persistent sds-selected-bottom-sheet"
        v-if="selectedSdses.length > 0"
      >
        <v-sheet class="sds-selected-bottom-sheet-child text-center">
          <div class="wrap-container d-flex align-center">
            <div class="bottom-sheet-buttons">
              <div class="d-flex align-center">
                <v-btn
                  v-if="isEditable"
                  elevation="0"
                  class="ml-3"
                  :disabled="!hasPermission(P.SDS_EDIT)"
                  @click="isBulkUpdateDialogVisible = true"
                >
                  一括編集
                </v-btn>

                <v-btn
                  v-if="isExportable"
                  elevation="0"
                  class="ml-3"
                  :disabled="!hasPermission(P.SDS_EXPORT)"
                  @click="isExportDialogVisible = true"
                >
                  エクスポート
                </v-btn>

                <div class="sds-selected-bottom-sheet-message">
                  {{ selectedSdses.length }}件選択中
                </div>
              </div>
              <div>
                <v-btn
                  elevation="0"
                  class="ml-3"
                  @click="download"
                  v-if="isDownloadable"
                >CSVダウンロード</v-btn
                >

                <v-btn
                  elevation="0"
                  color="error"
                  class="ml-3"
                  :disabled="!hasPermission(P.SDS_DELETE)"
                  @click="isDeleteDialogVisible = true"
                >
                  ファイル削除
                </v-btn>
              </div>
            </div>
          </div>
        </v-sheet>
      </div>
    </transition>
    <ExportDialog v-model="isExportDialogVisible" :selectedSdsCount="selectedSdses.length" @export="exportSelectedSdses" />
    <BulkUpdateDialog v-model="isBulkUpdateDialogVisible" :selectedSdses="selectedSdses" @update="updateSelectedSdses"/>
    <BulkDeleteDialog v-model="isDeleteDialogVisible" :selectedSdsCount="selectedSdses.length" @delete="deleteSelectedSdses" />
  </div>
</template>

<script setup lang="ts">
import { PropType, ref } from 'vue';

import { Sds } from '@/interfaces/model/general/sds';
import { UpdateCompanySdsesRequestBody } from '@/interfaces/api/general/company';
import ExportDialog from '@/views/components/views/dashboard/bottomSheet/ExportDialog.vue';
import BulkDeleteDialog from '@/views/components/views/dashboard/bottomSheet/BulkDeleteDialog.vue';
import BulkUpdateDialog from '@/views/components/views/dashboard/bottomSheet/BulkUpdateDialog.vue';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';

defineProps({
  selectedSdses: {
    type: Array as PropType<Sds[]>,
    default: [],
  },
  isEditable: {
    type: Boolean,
    default: false,
    required: false,
  },
  isDownloadable: {
    type: Boolean,
    default: false,
    required: false,
  },
  isExportable: {
    type: Boolean,
    default: false,
    required: false,
  }
});

const emits = defineEmits<{
  (e: 'download'): void;
  (e: 'delete'): void;
  (e: 'export'): void;
  (e: 'update', form: Omit<UpdateCompanySdsesRequestBody, 'sds_uuid_list'>): void;
}>();

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const download = (): void => {
  emits('download');
};

const exportSelectedSdses = (): void => {
  emits('export');
};

const deleteSelectedSdses = (): void => {
  emits('delete');
};

const updateSelectedSdses = (form: Omit<UpdateCompanySdsesRequestBody, 'sds_uuid_list'>): void => {
  emits('update', form);
};

const isExportDialogVisible = ref(false);
const isDeleteDialogVisible = ref(false);
const isBulkUpdateDialogVisible = ref(false);
</script>

<style scoped>
.bottom-sheet-buttons {
  flex-grow: 1;
  display: flex;
  justify-content: space-between;
}
</style>
