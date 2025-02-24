<template>
  <v-dialog
    v-model="model"
    width="500"
    @keydown.esc="closeDialog"
    @click:outside="closeDialog"
  >
    <v-card outlined>
      <v-progress-linear indeterminate color="secondary"></v-progress-linear>
      <v-card-title style="background-color: #eeeeee">
        CSVファイルでのSDSの一括編集が進行中です。
      </v-card-title>
      <v-divider />
      <v-card-text class="mt-2">
        現在CSVファイルによる一括更新を実行しています。<br />
        処理が完了しましたら、メールにてお知らせいたしますので今しばらくお待ちください。<br />
        ※大量のデータを処理する場合、完了までにお時間を要することがございます。<br />
        ※このウィンドウを閉じても処理は継続されます。
      </v-card-text>
      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn color="cancel" text @click="handleCloseClick">閉じる</v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>
<script setup lang="ts">
import { computed } from 'vue';

const props = defineProps<{
  value: boolean;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const closeDialog = () => {
  model.value = false;
};

const handleCloseClick = () => {
  closeDialog();
};
</script>
