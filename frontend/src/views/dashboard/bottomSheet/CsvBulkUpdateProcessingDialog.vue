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
        {{ $t(m.csvProcessModalHeaderTitle) }}
      </v-card-title>
      <v-divider />
      <v-card-text class="mt-2">
        {{ $t(m.csvProcessModalBodyFText) }}<br />
        {{ $t(m.csvProcessModalBodySText) }}<br />
        {{ $t(m.csvProcessModalBodyTText) }}<br />
        {{ $t(m.csvProcessModalBodyLText) }}
      </v-card-text>
      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn color="cancel" text @click="handleCloseClick">{{
          $t(sharedMessages.close)
        }}</v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>
<script setup lang="ts">
import { computed } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  csvProcessModalHeaderTitle: 'CSVファイルでのSDSの一括編集が進行中です。',
  csvProcessModalBodyFText: '現在CSVファイルによる一括更新を実行しています。',
  csvProcessModalBodySText:
    '処理が完了しましたら、メールにてお知らせいたしますので今しばらくお待ちください。',
  csvProcessModalBodyTText:
    '※大量のデータを処理する場合、完了までにお時間を要することがございます。',
  csvProcessModalBodyLText: '※このウィンドウを閉じても処理は継続されます。',
});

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
