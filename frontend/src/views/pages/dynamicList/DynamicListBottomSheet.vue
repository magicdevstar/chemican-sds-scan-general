<template>
  <div>
    <BaseBottomSheet :show="selectedDynamicLists.length > 0">
      <div class="d-flex align-center">
        <v-btn
          elevation="0"
          class="ml-3"
          :disabled="!hasPermission(P.CHECK_LIST_EDIT)"
          @click="isResumeDialogVisible = true"
        >
          {{ $t(m.resumeUpdate) }}
        </v-btn>
        <div class="sds-selected-bottom-sheet-message">
          {{ selectedDynamicLists.length }}{{ $t(m.selectedCount) }}
        </div>
      </div>
      <div>
        <v-btn
          elevation="0"
          color="error"
          class="ml-3"
          :disabled="!hasPermission(P.CHECK_LIST_EDIT)"
          @click="isSuspendDialogVisible = true"
        >
          {{ $t(sharedMessages.statusUpdateSuspended) }}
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
import BaseBottomSheet from '@/views/base/BaseBottomSheet.vue';
import BulkResumeDynamicListDialog from '@/views/dashboard/bottomSheet/BulkResumeDynamicListDialog.vue';
import BulkSuspendDynamicListDialog from '@/views/dashboard/bottomSheet/BulkSuspendDynamicListDialog.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  resumeUpdate: '更新再開',
  selectedCount: '件選択中',
});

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

<style scoped></style>
