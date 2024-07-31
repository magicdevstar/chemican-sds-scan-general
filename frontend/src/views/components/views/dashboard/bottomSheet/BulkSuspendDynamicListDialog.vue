<template>
  <v-dialog
    v-model="model"
    width="500"
    keydown.esc="closeDialog"
    @click:outside="closeDialog"
  >
    <BaseFormCard
      :header="`選択した${selectedDynamicLists.length}件の更新を中止しますか?`"
    >
      <template #content>
        <v-card-text class="mt-2">
          「実行する」をクリックすると、選択された{{
            selectedDynamicLists.length
          }}件のチェックリストの更新を停止します。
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
            キャンセル
          </v-btn>
          <v-btn
            class="font-weight-bold"
            color="primary"
            text
            @click="handleSuspendClick"
            >実行する</v-btn
          >
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { DynamicList } from '@/interfaces/model/general/dynamicList';
import { computed } from 'vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';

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
