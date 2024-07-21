<template>
  <div>
    <BaseBottomSheet :show="selectedDynamicLists.length > 0">
      <div class="d-flex align-center">
        <v-btn
          elevation="0"
          class="ml-3"
          @click="isResumeDialogVisible = true"
          :disabled="!hasPermission(P.CHECK_LIST_EDIT)"
        >更新再開</v-btn
        >
        <div class="sds-selected-bottom-sheet-message">
          {{ selectedDynamicLists.length }}件選択中
        </div>
      </div>
      <div>
        <v-btn
          elevation="0"
          color="error"
          class="ml-3"
          @click="isSuspendDialogVisible = true"
          :disabled="!hasPermission(P.CHECK_LIST_EDIT)"
        >
          更新中止
        </v-btn>
      </div>
    </BaseBottomSheet>
    <BulkResumeDynamicListDialog
      v-model="isResumeDialogVisible"
      :selected-dynamic-lists="selectedDynamicLists"
      @resume="emits('resume')"
    />
    <BulkSuspendDynamicListDialog
      v-model="isSuspendDialogVisible"
      :selected-dynamic-lists="selectedDynamicLists"
      @suspend="emits('suspend')"
    />
  </div>
</template>

<script setup lang="ts">
import { DynamicList } from '@/interfaces/model/general/dynamicList';
import BaseBottomSheet from '@/views/components/base/BaseBottomSheet.vue';
import BulkResumeDynamicListDialog
  from '@/views/components/views/dashboard/bottomSheet/BulkResumeDynamicListDialog.vue';
import BulkSuspendDynamicListDialog
  from '@/views/components/views/dashboard/bottomSheet/BulkSuspendDynamicListDialog.vue';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { ref } from 'vue';

defineProps<{
  selectedDynamicLists: DynamicList[];
}>();

const emits = defineEmits<{
  (e: 'suspend'): void;
  (e: 'resume'): void;
}>();

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const isSuspendDialogVisible = ref(false);
const isResumeDialogVisible = ref(false);
</script>

<style scoped>
</style>
