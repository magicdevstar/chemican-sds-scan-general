<template>
  <div tabindex="-1" class="v-dialog__content v-dialog__content--active">
    <transition name="bottom-sheet-transition">
      <div
        class="v-dialog v-bottom-sheet v-dialog--active v-dialog--persistent sds-selected-bottom-sheet"
        v-if="selectedSdsCount > 0"
      >
        <v-sheet class="sds-selected-bottom-sheet-child text-center">
          <div class="wrap-container d-flex align-center">
            <div class="bottom-sheet-buttons">
              <div class="d-flex align-center">
                <v-btn
                  elevation="0"
                  class="ml-3"
                  :disabled="!hasPermission(P.SDS_DELETE)"
                  @click="isBulkUpdateDialogVisible = true"
                >
                  一括編集
                </v-btn>

                <v-dialog v-model="isExportDialogVisible" width="500" v-if="isExportable">
                  <template #activator="{ on, attrs }">
                    <v-btn
                      elevation="0"
                      class="ml-3"
                      v-bind="attrs"
                      v-on="on"
                      :disabled="!hasPermission(P.SDS_DELETE)"
                    >
                      エクスポート
                    </v-btn>
                  </template>
                  <v-card>
                    <template slot="progress">
                      <v-progress-linear
                        color="primary"
                        height="10"
                        indeterminate
                      ></v-progress-linear>
                    </template>
                    <v-card-title class="text-h5 lighten-2">
                      選択した{{ selectedSdsCount }}件をエクスポートしますか？
                    </v-card-title>

                    <v-card-text>
                      「エクスポートする」をクリックすると、ご自身のメールアドレスにファイルダウンロードURLが記載されたメールが送信されます。<br />
                      <br />
                      ステータスが「分析完了」「編集中」「完了」のみデータがエクスポートされます。(分析中のデータはエクスポートされません)<br />
                      <br />
                      ※データ出力には最大で60分程度かかる可能性があります。
                    </v-card-text>

                    <v-divider></v-divider>

                    <v-card-actions>
                      <v-spacer></v-spacer>
                      <v-btn
                        color="cancel"
                        text
                        @click="closeExportDialog"
                      >
                        キャンセル
                      </v-btn>
                      <v-btn
                        color="primary"
                        text
                        @click="exportSelectedSds"
                      >
                        エクスポートする
                      </v-btn>
                    </v-card-actions>
                  </v-card>
                </v-dialog>
                <div class="sds-selected-bottom-sheet-message">
                  {{ selectedSdsCount }}件選択中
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
    <BulkUpdateDialog v-model="isBulkUpdateDialogVisible" />
    <BulkDeleteDialog v-model="isDeleteDialogVisible" :selectedSdsCount="selectedSdsCount" @delete="deleteSelectedSds" />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import BulkDeleteDialog from '@/views/components/views/dashboard/bottomSheet/BulkDeleteDialog.vue';
import BulkUpdateDialog from '@/views/components/views/dashboard/bottomSheet/BulkUpdateDialog.vue';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';

defineProps({
  selectedSdsCount: {
    type: Number,
    default: 0,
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
}>();

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const download = (): void => {
  emits('download');
};

const exportSelectedSds = (): void => {
  emits('export');
  isExportDialogVisible.value = false;
};

const deleteSelectedSds = (): void => {
  emits('delete');
};

const isExportDialogVisible = ref(false);
const isDeleteDialogVisible = ref(false);
const isBulkUpdateDialogVisible = ref(false);

const closeExportDialog = (): void => {
  isExportDialogVisible.value = false;
}
</script>

<style scoped>
.bottom-sheet-buttons {
  flex-grow: 1;
  display: flex;
  justify-content: space-between;
}
</style>
