<template>
  <v-dialog
    v-model="model"
    width="500"
    @keydown.esc="closeDialog"
    @click:outside="closeDialog"
  >
    <BaseFormCard
      :header="`${$t(m.resumeUpdateHeader, {
        count: selectedDynamicLists.length,
      })}`"
    >
      <template #content>
        <v-card-text class="mt-2">
          {{
            $t(m.resumeUpdateContent, { count: selectedDynamicLists.length })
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
            @click="handleResumeClick"
            >{{ $t(sharedMessages.execute) }}</v-btn
          >
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { defineMessages } from '@/lib/i18n';
import { DynamicList } from '@/interfaces/model/general/dynamicList';
import { computed } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  resumeUpdateHeader: '選択した{count}件の更新を再開しますか?',
  resumeUpdateContent:
    '「実行する」をクリックすると、選択された{count}件のチェックリストの更新を再開します。',
});

const props = defineProps<{
  value: boolean;
  selectedDynamicLists: DynamicList[];
}>();
const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'resume'): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const closeDialog = () => {
  model.value = false;
};

const handleResumeClick = () => {
  emit('resume');
  closeDialog();
};

const handleCancelClick = () => {
  closeDialog();
};
</script>
