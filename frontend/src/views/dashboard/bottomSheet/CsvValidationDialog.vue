<template>
  <div>
    <v-dialog
      v-model="model"
      width="500"
      persistent
      @keydown.esc="showCancelConfirmation"
    >
      <BaseFormCard
        :header="
          $t(m.csvValidateModalHeaderTitle) +
          `${props.totalChangedNumber}` +
          $t(m.csvValidateModalHeaderSubTitle)
        "
      >
        <template #content>
          <v-container>
            <v-alert
              dense
              outlined
              prominent
              icon="mdi-alert-octagon-outline"
              type="error"
            >
              {{ $t(m.csvValidateWarningFMsg) }}<br />
              {{ $t(m.csvValidateWarningSMsg) }}
            </v-alert>
            <v-card-text>
              {{ $t(m.csvValidateRefMainFMsg) }} {{ props.totalChangedNumber }}
              {{ $t(m.csvValidateRefMainSMsg) }}<br />
              {{ $t(m.csvValidateRefSubMsg) }}
            </v-card-text>
            <v-divider></v-divider>
            <div>
              <v-card-text>
                <strong>{{ $t(sharedMessages.sdsName) }}</strong
                ><br />
                {{ props.nameChangedNumber }} {{ $t(m.sdsCountBody) }}
              </v-card-text>
              <v-divider></v-divider>
              <v-card-text>
                <strong>{{ $t(sharedMessages.riskAssessmentDate) }}</strong
                ><br />
                {{ props.riskAssessDateChangedNumber }} {{ $t(m.sdsCountBody) }}
              </v-card-text>
              <v-divider></v-divider>
              <v-card-text>
                <strong>{{ $t(sharedMessages.supplierConfirmedAt) }}</strong
                ><br />
                {{ props.supplierConfirmationDateChangedNumber }}
                {{ $t(m.sdsCountBody) }}
              </v-card-text>
              <v-divider></v-divider>
              <v-card-text>
                <strong>{{ $t(sharedMessages.tag) }}</strong
                ><br />
                {{ props.tagChangedNumber }} {{ $t(m.sdsCountBody) }}
              </v-card-text>
              <v-divider></v-divider>
              <v-card-text>
                <strong>{{ $t(sharedMessages.departments) }}</strong
                ><br />
                {{ props.departmentChangedNumber }} {{ $t(m.sdsCountBody) }}
              </v-card-text>
              <v-divider></v-divider>
              <v-card-text>
                <strong>{{ $t(sharedMessages.productCode) }}</strong
                ><br />
                {{ props.productCodeChangedNumber }} {{ $t(m.sdsCountBody) }}
              </v-card-text>
            </div>
          </v-container>
        </template>
        <template #action>
          <v-card-actions>
            <v-btn color="cancel" text @click="showCancelConfirmation">{{
              $t(sharedMessages.cancel)
            }}</v-btn>
            <v-spacer></v-spacer>
            <template>
              <v-btn color="cancel" text @click="showCancelConfirmation">{{
                $t(sharedMessages.back)
              }}</v-btn>
              <v-btn color="primary" text @click="handleExecuteClick">{{
                $t(sharedMessages.execute)
              }}</v-btn>
            </template>
          </v-card-actions>
        </template>
      </BaseFormCard>
    </v-dialog>

    <!-- キャンセル確認用ダイアログ -->
    <v-dialog v-model="cancelConfirmationDialog" max-width="400">
      <v-card>
        <v-card-title class="headline">{{
          $t(m.sdsVaildateModalCancelHeader)
        }}</v-card-title>
        <v-card-text>
          {{ $t(m.sdsValidateModalCancelBody) }}
        </v-card-text>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn color="primary" text @click="cancelConfirmationDialog = false">
            {{ $t(m.sdsValidateModalCancelConfirm) }}
          </v-btn>
          <v-btn color="error" text @click="confirmCancel">
            {{ $t(m.sdsValidateModalCancel) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';

import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  csvValidateModalHeaderTitle: 'このCSVファイルで',
  csvValidateModalHeaderSubTitle: '件のSDSが更新されます。実行しますか？',
  csvValidateWarningFMsg: 'この操作を実行後には取り消しができません。',
  csvValidateWarningSMsg:
    '必ず以下の更新内容にお間違いがないかご確認のうえ実行してください。',
  csvValidateRefMainFMsg: '「実行する」をクリックすると、選択された',
  csvValidateRefMainSMsg: '件のSDSファイルに以下の更新が適用されます。',
  csvValidateRefSubMsg:
    '※ 他部署のSDSを編集できるのは管理者権限での実行時のみです。',
  sdsCountBody: '件の更新',
  sdsVaildateModalCancelHeader: '操作を中止しますか？',
  sdsValidateModalCancelBody:
    '更新プロセスをキャンセルすると、変更内容は適用されません。続行しますか？',
  sdsValidateModalCancelConfirm: '更新を続ける',
  sdsValidateModalCancel: '更新を中止する',
});

const props = defineProps({
  value: {
    type: Boolean,
  },
  totalChangedNumber: {
    type: Number,
    default: 0,
    required: false,
  },
  nameChangedNumber: {
    type: Number,
    default: 0,
    required: false,
  },
  riskAssessDateChangedNumber: {
    type: Number,
    default: 0,
    required: false,
  },
  supplierConfirmationDateChangedNumber: {
    type: Number,
    default: 0,
    required: false,
  },
  departmentChangedNumber: {
    type: Number,
    default: 0,
    required: false,
  },
  tagChangedNumber: {
    type: Number,
    default: 0,
    required: false,
  },
  productCodeChangedNumber: {
    type: Number,
    default: 0,
    required: false,
  },
});

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'uploadCSV', value: boolean, hideParentModal: boolean): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

// キャンセル確認ダイアログの状態
const cancelConfirmationDialog = ref(false);

// キャンセルボタンクリック時の処理
const showCancelConfirmation = () => {
  cancelConfirmationDialog.value = true;
};

// キャンセル確認ダイアログで「更新を中止する」をクリックした時の処理
const confirmCancel = () => {
  cancelConfirmationDialog.value = false;
  model.value = false;
};

const handleExecuteClick = () => {
  emit('uploadCSV', true, false);
  model.value = false;
};
</script>
