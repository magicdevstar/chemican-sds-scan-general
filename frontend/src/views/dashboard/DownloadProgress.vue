<template>
  <div class="text-center">
    <v-dialog v-model="localDialogShow" hide-overlay persistent width="300">
      <v-card color="primary" dark>
        <v-card-text class="pt-3">
          {{ $t(m.preparingDownload) }}
          <v-progress-linear
            indeterminate
            color="white"
            class="mb-0 mt-3"
          ></v-progress-linear>
        </v-card-text>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn text color="white" @click="cancelExport">{{
            $t(sharedMessages.cancel)
          }}</v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { defineProps, defineEmits, ref, watch } from 'vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  preparingDownload:
    'ダウンロード準備中です。ファイル数が多い場合、数分かかる場合があります。',
});

const props = defineProps({
  dialogShow: {
    type: Boolean,
    default: false,
  },
});

const emits = defineEmits(['cancelExportCreateSimple']);
const localDialogShow = ref(props.dialogShow);

watch(
  () => props.dialogShow,
  (newValue) => {
    localDialogShow.value = newValue;
  }
);

const cancelExport = () => {
  emits('cancelExportCreateSimple');
  localDialogShow.value = false;
};
</script>
