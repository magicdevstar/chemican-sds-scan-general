<template>
  <v-dialog v-model="value" width="500" @click:outside="closeDialog">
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
          @click="handleCancelClick"
        >
          キャンセル
        </v-btn>
        <v-btn
          color="primary"
          text
          @click="handleExportClick"
        >
          エクスポートする
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>
<script setup lang="ts">
import { computed } from 'vue';

const props = defineProps<{
  value: boolean;
  selectedSdsCount: number;
}>();
const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'export'): void;
}>();

const model = computed({
  get: () => props.value,
  set: value => emit('input', value),
})

const closeDialog = () => {
  model.value = false;
};

const handleExportClick = () => {
  emit('export');
  closeDialog();
};
const handleCancelClick = () => {
  closeDialog();
};
</script>
