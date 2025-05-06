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
        {{ $t(m.pdfDownloadProcessModalHeaderTitle) }}
      </v-card-title>
      <v-divider />
      <v-card-text class="mt-2">
        {{ $t(m.pdfDownloadProcessModalBodyFText) }}<br />
        {{ $t(sharedMessages.bulkEditProcessModalBodySText) }}<br />
        {{ $t(sharedMessages.bulkEditProcessModalBodyTText) }}<br />
        {{ $t(sharedMessages.bulkEditProcessModalBodyLText) }}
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
  pdfDownloadProcessModalHeaderTitle: 'SDSのダウンロードが進行中です。',
  pdfDownloadProcessModalBodyFText: '宛先SDSファイルの一括ダウンロード中です。',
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
