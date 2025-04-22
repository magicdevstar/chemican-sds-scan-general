<template>
  <v-dialog
    v-model="model"
    width="500"
    @keydown.esc="closeDialog"
    @click:outside="closeDialog"
  >
    <BaseFormCard :header="$t(m.pdfDownloadModalHeader)">
      <template #content>
        <v-card-text class="mt-2">
          {{ $t(m.pdfDownloadProcessModalBodyFText) }}<br />
          {{ $t(m.pdfDownloadProcessModalBodySText) }}<br />
          {{ $t(m.pdfDownloadProcessModalBodyTText) }}<br />
        </v-card-text>
        <v-card-text class="mt-2" style="display: flex; align-items: center">
          <svg
            width="30"
            height="30"
            viewBox="0 0 20 20"
            fill="none"
            xmlns="http://www.w3.org/2000/svg"
          >
            <path
              d="M9.99992 13.3333L5.83325 9.16665L6.99992 7.95831L9.16658 10.125V3.33331H10.8333V10.125L12.9999 7.95831L14.1666 9.16665L9.99992 13.3333ZM4.99992 16.6666C4.54159 16.6666 4.14922 16.5035 3.82284 16.1771C3.49645 15.8507 3.33325 15.4583 3.33325 15V12.5H4.99992V15H14.9999V12.5H16.6666V15C16.6666 15.4583 16.5034 15.8507 16.177 16.1771C15.8506 16.5035 15.4583 16.6666 14.9999 16.6666H4.99992Z"
              fill="grey"
            />
          </svg>
          <div style="margin-left: 10px">
            <span style="font-weight: bold">
              {{ $t(m.pdfDownloadProcessModalBodyLText) }}<br />
            </span>
            <span style="color: green">{{ donwloadableCount }}</span> /
            {{ MAX_MONTHLY_BULK_DOWNLOADABLE_COUNT }}
            {{ $t(m.pdfDownloadProcessStatus) }}
          </div>
        </v-card-text>
      </template>
      <template #action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <div>
            <v-btn
              color="cancel"
              style="font-weight: bold"
              text
              @click="handleCancelClick"
              >{{ $t(sharedMessages.cancel) }}</v-btn
            >
            <v-btn
              color="primary"
              style="font-weight: bold"
              text
              @click="handleExecuteClick"
              >{{ $t(sharedMessages.execute) }}</v-btn
            >
          </div>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { computed } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import sharedMessages from '@/lib/shared-messages';
import { defineMessages } from '@/lib/i18n';
import { MAX_MONTHLY_BULK_DOWNLOADABLE_COUNT } from '@/lib/constant';

const m = defineMessages({
  pdfDownloadModalHeader: '選択中のSDSをダウンロードしますか？',
  pdfDownloadProcessModalBodyFText:
    '「実行する」をクリックすると、ご自身のメールアドレスにファイルダウンロードURLが記載されたメールが送信されます。',
  pdfDownloadProcessModalBodySText: `※SDS一括ダウンロード機能は、1テナント内で月に${MAX_MONTHLY_BULK_DOWNLOADABLE_COUNT}回までとなります。`,
  pdfDownloadProcessModalBodyTText:
    '※一度の操作でダウンロードできるファイル数は最大3000件です。',
  pdfDownloadProcessModalBodyLText: 'ダウンロード残数',
  pdfDownloadProcessStatus: '（今月）',
});

const props = defineProps<{
  value: boolean;
  pdfDownloadCount: number;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'download'): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const donwloadableCount = computed((): number => {
  return MAX_MONTHLY_BULK_DOWNLOADABLE_COUNT - props.pdfDownloadCount;
});

const closeDialog = () => {
  model.value = false;
};

const handleExecuteClick = () => {
  emit('download');
  closeDialog();
};

const handleCancelClick = () => {
  closeDialog();
};
</script>
