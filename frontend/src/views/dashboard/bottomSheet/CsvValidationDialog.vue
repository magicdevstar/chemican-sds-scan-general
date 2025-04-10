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
          !props.validationErrorMsgs.errorCount
            ? `${$t(m.csvValidateModalHeaderTitle)}` +
              `${props.totalChangedNumber}` +
              `${$t(m.csvValidateModalHeaderSubTitle)}`
            : `${$t(m.csvFileNeedUpdate)}`
        "
      >
        <template #content>
          <v-container>
            <v-alert
              v-if="!props.validationErrorMsgs.errorCount"
              dense
              outlined
              prominent
              icon="mdi-alert-octagon-outline"
              type="error"
            >
              {{ $t(m.csvValidateWarningFMsg) }}<br />
              {{ $t(m.csvValidateWarningSMsg) }}
            </v-alert>
            <v-alert
              v-else
              dense
              outlined
              prominent
              type="error"
              icon="mdi mdi-alert-outline"
            >
              {{ $t(m.csvFileHasError) }}
            </v-alert>
            <v-card-text v-if="!props.validationErrorMsgs.errorCount">
              {{ $t(m.csvValidateRefMainFMsg) }} {{ props.totalChangedNumber }}
              {{ $t(m.csvValidateRefMainSMsg) }}<br />
              {{ $t(m.csvValidateRefSubMsg) }}
            </v-card-text>
            <v-card-text v-else>
              {{ $t(m.csvFileUploadAgain) }}
            </v-card-text>
            <v-divider></v-divider>
            <div>
              <!-- sds id -->
              <v-card-text v-if="props.validationErrorMsgs.sdsID.length">
                <strong>SDS ID</strong><br />
                <div
                  v-for="(error, index) in props.validationErrorMsgs.sdsID"
                  :key="index"
                  style="color: #ff5252"
                >
                  <v-icon middle color="error" class="mr-2"
                    >mdi-alert-outline</v-icon
                  >
                  {{
                    $t(sharedMessages.rowIndex, { rowIndex: error.rowIndex })
                  }}:
                  {{ error.message }}
                </div>
              </v-card-text>
              <v-divider></v-divider>
              <!-- sds name -->
              <v-card-text>
                <strong>{{ $t(sharedMessages.sdsName) }}</strong
                ><br />
                <div v-if="!props.validationErrorMsgs.pdfName.length">
                  {{ props.nameChangedNumber }} {{ $t(m.sdsCountBody) }}
                </div>
                <div
                  v-for="(error, index) in props.validationErrorMsgs.pdfName"
                  :key="index"
                  style="color: #ff5252"
                >
                  <v-icon middle color="error" class="mr-2"
                    >mdi-alert-outline</v-icon
                  >
                  {{
                    $t(sharedMessages.rowIndex, { rowIndex: error.rowIndex })
                  }}:
                  {{ error.message }}
                </div>
              </v-card-text>
              <v-divider></v-divider>
              <!-- sds risk access date-->
              <v-card-text>
                <strong>{{ $t(sharedMessages.riskAssessmentDate) }}</strong
                ><br />
                <div v-if="!props.validationErrorMsgs.riskAssessDate.length">
                  {{ props.riskAssessDateChangedNumber }}
                  {{ $t(m.sdsCountBody) }}
                </div>

                <div
                  v-for="(error, index) in props.validationErrorMsgs
                    .riskAssessDate"
                  :key="index"
                  style="color: #ff5252"
                >
                  <v-icon middle color="error" class="mr-2"
                    >mdi-alert-outline</v-icon
                  >
                  {{
                    $t(sharedMessages.rowIndex, { rowIndex: error.rowIndex })
                  }}:
                  {{ error.message }}
                </div>
              </v-card-text>
              <v-divider></v-divider>
              <!-- sds supplier confirmation date access date-->
              <v-card-text>
                <strong>{{ $t(sharedMessages.supplierConfirmedAt) }}</strong
                ><br />
                <div
                  v-if="
                    !props.validationErrorMsgs.supplierConfirmationDate.length
                  "
                >
                  {{ props.supplierConfirmationDateChangedNumber }}
                  {{ $t(m.sdsCountBody) }}
                </div>
                <div
                  v-for="(error, index) in props.validationErrorMsgs
                    .supplierConfirmationDate"
                  :key="index"
                  style="color: #ff5252"
                >
                  <v-icon middle color="error" class="mr-2"
                    >mdi-alert-outline</v-icon
                  >
                  {{
                    $t(sharedMessages.rowIndex, { rowIndex: error.rowIndex })
                  }}:
                  {{ error.message }}
                </div>
              </v-card-text>
              <v-divider></v-divider>
              <!-- sds department-->
              <v-card-text>
                <strong>{{ $t(sharedMessages.departments) }}</strong
                ><br />
                <div v-if="!props.validationErrorMsgs.department.length">
                  {{ props.departmentChangedNumber }}
                  {{ $t(m.sdsCountBody) }}
                </div>
                <div
                  v-for="(error, index) in props.validationErrorMsgs.department"
                  :key="index"
                  style="color: #ff5252"
                >
                  <v-icon middle color="error" class="mr-2"
                    >mdi-alert-outline</v-icon
                  >
                  {{
                    $t(sharedMessages.rowIndex, { rowIndex: error.rowIndex })
                  }}:
                  {{ error.message }}
                </div>
              </v-card-text>
              <v-divider></v-divider>
              <!-- sds tag-->
              <v-card-text>
                <strong>{{ $t(sharedMessages.tag) }}</strong
                ><br />
                <div v-if="!props.validationErrorMsgs.tag.length">
                  {{ props.tagChangedNumber }}
                  {{ $t(m.sdsCountBody) }}
                </div>
                <div
                  v-for="(error, index) in props.validationErrorMsgs.tag"
                  :key="index"
                  style="color: #ff5252"
                >
                  <v-icon middle color="error" class="mr-2"
                    >mdi-alert-outline</v-icon
                  >
                  {{
                    $t(sharedMessages.rowIndex, { rowIndex: error.rowIndex })
                  }}:
                  {{ error.message }}
                </div>
              </v-card-text>
              <v-divider></v-divider>
              <!-- sds product code-->
              <v-card-text>
                <strong>{{ $t(sharedMessages.productCode) }}</strong
                ><br />
                <div v-if="!props.validationErrorMsgs.productCode.length">
                  {{ props.productCodeChangedNumber }}
                  {{ $t(m.sdsCountBody) }}
                </div>
                <div
                  v-for="(error, index) in props.validationErrorMsgs
                    .productCode"
                  :key="index"
                  style="color: #ff5252"
                >
                  <v-icon middle color="error" class="mr-2"
                    >mdi-alert-outline</v-icon
                  >
                  {{
                    $t(sharedMessages.rowIndex, { rowIndex: error.rowIndex })
                  }}:
                  {{ error.message }}
                </div>
              </v-card-text>
              <v-divider></v-divider>
              <!-- sds assigned user-->
              <v-card-text>
                <strong>{{ $t(sharedMessages.assignedUser) }}</strong
                ><br />
                <div v-if="!props.validationErrorMsgs.assignedUser.length">
                  {{ props.assignedUserChangedNumber }}
                  {{ $t(m.sdsCountBody) }}
                </div>
                <div
                  v-for="(error, index) in props.validationErrorMsgs
                    .assignedUser"
                  :key="index"
                  style="color: #ff5252"
                >
                  <v-icon middle color="error" class="mr-2"
                    >mdi-alert-outline</v-icon
                  >
                  {{
                    $t(sharedMessages.rowIndex, { rowIndex: error.rowIndex })
                  }}:
                  {{ error.message }}
                </div>
              </v-card-text>
              <v-divider></v-divider>
            </div>
          </v-container>
        </template>
        <template #action>
          <v-card-actions>
            <v-btn color="cancel" text @click="confirmCancel">
              <strong>{{ $t(sharedMessages.back) }}</strong>
            </v-btn>
            <v-spacer> </v-spacer>
            <div>
              <v-btn color="cancel" text @click="showCancelConfirmation">
                <strong>{{ $t(sharedMessages.cancel) }}</strong>
              </v-btn>
              <v-btn
                v-if="props.validationErrorMsgs.errorCount === 0"
                color="primary"
                text
                @click="handleExecuteClick"
              >
                <strong>{{ $t(sharedMessages.execute) }}</strong>
              </v-btn>
            </div>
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
          <v-btn color="error" text @click="cancelCsvBulkUpdate">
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

interface ErrorMsg {
  rowIndex: number;
  message: string;
}

interface ValidationResult {
  errorCount: number;
  sdsID: ErrorMsg[];
  pdfName: ErrorMsg[];
  riskAssessDate: ErrorMsg[];
  supplierConfirmationDate: ErrorMsg[];
  tag: ErrorMsg[];
  department: ErrorMsg[];
  productCode: ErrorMsg[];
  assignedUser: ErrorMsg[];
}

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
  csvFileNeedUpdate: 'このCSVファイルは修正が必要です。',
  csvFileHasError: 'CSVファイルにエラーがあります。',
  csvFileUploadAgain: 'CSVファイルを修正し、再度アップロードしてください。',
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
  assignedUserChangedNumber: {
    type: Number,
    default: 0,
    required: false,
  },
  validationErrorMsgs: {
    type: Object as () => ValidationResult,
    default: () => ({
      errorCount: 0,
      sdsID: [],
      pdfName: [],
      riskAssessDate: [],
      supplierConfirmationDate: [],
      tag: [],
      department: [],
      productCode: [],
      assignedUser: [],
    }),
    required: false,
  },
});

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'uploadCSV', value: boolean, hideParentModal: boolean): void;
  (e: 'closeCsvUploadForm'): void;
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

const cancelCsvBulkUpdate = () => {
  cancelConfirmationDialog.value = false;
  model.value = false;
  emit('closeCsvUploadForm');
};

const handleExecuteClick = () => {
  emit('uploadCSV', true, false);
  model.value = false;
};
</script>
