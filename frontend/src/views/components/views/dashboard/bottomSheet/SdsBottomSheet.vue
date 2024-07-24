<template>
  <div>
    <BaseBottomSheet :show="selectedSdses.length > 0">
      <div class="d-flex align-center">
        <v-btn
          v-if="isEditable"
          elevation="0"
          class="ml-3"
          :disabled="!hasPermission(P.SDS_EDIT_OWN_DEPARTMENT)"
          @click="isBulkUpdateDialogVisible = true"
        >
          一括編集
        </v-btn>

        <div class="sds-selected-bottom-sheet-message">
          {{ selectedSdses.length }}件選択中
        </div>
      </div>
      <div>
        <v-btn
          v-if="isDownloadable"
          elevation="0"
          class="ml-3"
          @click="download"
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
    </BaseBottomSheet>
    <BulkUpdateDialog
      v-model="isBulkUpdateDialogVisible"
      :selected-sdses="selectedSdses"
      @update="updateSelectedSdses"
    />
    <BulkDeleteDialog
      v-model="isDeleteDialogVisible"
      :selected-sds-count="selectedSdses.length"
      @delete="deleteSelectedSdses"
    />
  </div>
</template>

<script setup lang="ts">
import { PropType, ref } from 'vue';
import BaseBottomSheet from '@/views/components/base/BaseBottomSheet.vue';
import { Sds } from '@/interfaces/model/general/sds';
import { UpdateCompanySdsesRequestBody } from '@/interfaces/api/general/company';
import BulkDeleteDialog from '@/views/components/views/dashboard/bottomSheet/BulkDeleteDialog.vue';
import BulkUpdateDialog from '@/views/components/views/dashboard/bottomSheet/BulkUpdateDialog.vue';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';

defineProps({
  selectedSdses: {
    type: Array as PropType<Sds[]>,
    default: () => [],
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
});

const emits = defineEmits<{
  (e: 'download'): void;
  (e: 'delete'): void;
  (
    e: 'update',
    form: Omit<UpdateCompanySdsesRequestBody, 'sds_uuid_list'>
  ): void;
}>();

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const download = (): void => {
  emits('download');
};

const deleteSelectedSdses = (): void => {
  emits('delete');
};

const updateSelectedSdses = (
  form: Omit<UpdateCompanySdsesRequestBody, 'sds_uuid_list'>
): void => {
  emits('update', form);
};

const isDeleteDialogVisible = ref(false);
const isBulkUpdateDialogVisible = ref(false);
</script>

<style scoped>
</style>
