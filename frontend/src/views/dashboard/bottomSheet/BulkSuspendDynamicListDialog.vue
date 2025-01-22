<template>
  <v-dialog
    v-model="model"
    width="500"
    @keydown.esc="closeDialog"
    @click:outside="closeDialog"
  >
    <BaseFormCard
      :header="`${$t(m.updateCancelConfirmation, {
        count: selectedDynamicLists.length,
      })}`"
    >
      <template #content>
        <v-card-text class="mt-2">
          {{
            $t(m.updateCancelMessage, { count: selectedDynamicLists.length })
          }}
        </v-card-text>
      </template>
      <template #action>
        <v-divider></v-divider>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn
            class="font-weight-bold"
            color="cancel"
            text
            @click="handleCancelClick"
          >
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-btn
            class="font-weight-bold"
            color="primary"
            text
            @click="handleSuspendClick"
          >
            {{ $t(sharedMessages.execute) }}
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>

<script setup lang="ts">
import { DynamicList } from '@/interfaces/model/general/dynamicList';
import { computed } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  updateCancelConfirmation: '選択した{count}件の更新を中止しますか?',
  updateCancelMessage:
    '「実行する」をクリックすると、選択された{count}件のチェックリストの更新を停止します。',
});

const props = defineProps<{
  value: boolean;
  selectedDynamicLists: DynamicList[];
}>();
const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'suspend'): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const closeDialog = () => {
  model.value = false;
};

const handleSuspendClick = () => {
  emit('suspend');
  closeDialog();
};

const handleCancelClick = () => {
  closeDialog();
};
</script>
