<template>
  <v-dialog
    v-model="localValue"
    width="500"
    :retain-focus="false"
    :persistent="isLoading"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <BaseFormCard :header="$t(m.modalTitle)">
      <template #content>
        <v-card-text class="mt-2">
          <div class="mb-4">{{ $t(m.modalDescription) }}</div>
        </v-card-text>
      </template>

      <template #action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn
            color="cancel"
            text
            :loading="isLoading"
            @click="handleCancelClick"
          >
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-btn
            color="primary"
            text
            :loading="isLoading"
            @click="handleDeleteClick"
          >
            {{ $t(sharedMessages.deleteAction) }}
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import store from '@/store';
import { dispatchDeleteUserSearchCriteria } from '@/store/main/actionsMain';
import { readCompanyId, readUserProfile } from '@/store/main/getters';
import { ref, watch } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { SDS_FILTER_LOCAL_STORAGE_KEY } from '@/composables/useSdsFilter';

const m = defineMessages({
  modalTitle: 'マイフィルターを削除しますか？',
  modalDescription:
    'この操作は取り消すことができません',
});

const props = defineProps<{
  value: boolean;
  searchCriteriaId: string;
}>();
const emits = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'deleted'): void;
}>();

const localValue = ref(props.value);

watch(
  () => props.value,
  (newValue) => {
    localValue.value = newValue;
  }
);

const isLoading = ref(false);

const closeDialog = () => {
  if (isLoading.value) {
    return;
  }

  localValue.value = false;
  emits('input', false);
};


const handleDeleteClick = async () => {
  isLoading.value = true;
  try {
    await dispatchDeleteUserSearchCriteria(store, {
      userId: readUserProfile(store).uuid,
      companyId: readCompanyId(store),
      searchCriteriaId: props.searchCriteriaId,
    });
    isLoading.value = false;
    closeDialog();
    emits('deleted');
  } catch (e) {
    isLoading.value = false;
  }
};

const handleCancelClick = () => {
  closeDialog();
};
</script>
<style scoped lang="scss">
.form-label {
  font-weight: 900;
}
</style>
