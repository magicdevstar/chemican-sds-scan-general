<template>
  <v-dialog v-model="value" width="500" @click:outside="closeDialog">
    <BaseFormCard :header="`一括編集`">
      <template v-slot:content>
        <v-card-text class="mt-2">
          <v-tabs>
            <v-tab>追加</v-tab>
            <v-tab>削除</v-tab>
          </v-tabs>
        </v-card-text>
      </template>
      <template v-slot:action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="handleCancelClick">
            キャンセル
          </v-btn>
          <v-btn color="primary" text @click="handleExecuteClick">実行する</v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { computed } from 'vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const props = defineProps<{
  value: boolean;
}>();
const emit = defineEmits<{
  (e: 'input', value: boolean): void
}>();

const model = computed({
  get: () => props.value,
  set: value => emit('input', value),
})

const closeDialog = () => {
  model.value = false;
};

const handleExecuteClick = () => {
  closeDialog();
};
const handleCancelClick = () => {
  closeDialog();
};
</script>
