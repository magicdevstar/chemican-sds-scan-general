<template>
  <div>
    <v-dialog
      v-model="model"
      width="500"
      persistent
      @keydown.esc="showCancelConfirmation"
    >
      <BaseFormCard
        :header="`このCSVファイルで${props.totalChangedNumber}件のSDSが更新されます。実行しますか？`"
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
              この操作を実行後には取り消しができません。<br />
              必ず以下の更新内容にお間違いがないかご確認のうえ実行してください。
            </v-alert>
            <v-card-text>
              「実行する」をクリックすると、選択された{{
                props.totalChangedNumber
              }}件のSDSファイルに以下の更新が適用されます。<br />
              ※ 他部署のSDSを編集できるのは管理者権限での実行時のみです。
            </v-card-text>
            <v-divider></v-divider>
            <div>
              <v-card-text>
                <strong>SDS名</strong><br />
                {{ props.nameChangedNumber }}件の更新
              </v-card-text>
              <v-divider></v-divider>
              <v-card-text>
                <strong>リスクアセスメント実施日</strong><br />
                {{ props.riskAssessDateChangedNumber }}件の更新
              </v-card-text>
              <v-divider></v-divider>
              <v-card-text>
                <strong>サプライヤーへの確認日</strong><br />
                {{ props.supplierConfirmationDateChangedNumber }}件の更新
              </v-card-text>
              <v-divider></v-divider>
              <v-card-text>
                <strong>タグ</strong><br />
                {{ props.tagChangedNumber }}件の更新
              </v-card-text>
              <v-divider></v-divider>
              <v-card-text>
                <strong>部署</strong><br />
                {{ props.departmentChangedNumber }}件の更新
              </v-card-text>
              <v-divider></v-divider>
              <v-card-text>
                <strong>製品コード情報</strong><br />
                {{ props.productCodeChangedNumber }}件の更新
              </v-card-text>
            </div>
          </v-container>
        </template>
        <template #action>
          <v-card-actions>
            <v-btn color="cancel" text @click="showCancelConfirmation">戻る</v-btn>
            <v-spacer></v-spacer>
            <template>
              <v-btn color="cancel" text @click="showCancelConfirmation">キャンセル</v-btn>
              <v-btn color="primary" text @click="handleExecuteClick">実行する</v-btn>
            </template>
          </v-card-actions>
        </template>
      </BaseFormCard>
    </v-dialog>
    
    <!-- キャンセル確認用ダイアログ -->
    <v-dialog v-model="cancelConfirmationDialog" max-width="400">
      <v-card>
        <v-card-title class="headline">操作を中止しますか？</v-card-title>
        <v-card-text>
          更新プロセスをキャンセルすると、変更内容は適用されません。続行しますか？
        </v-card-text>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn color="primary" text @click="cancelConfirmationDialog = false">
            更新を続ける
          </v-btn>
          <v-btn color="error" text @click="confirmCancel">
            更新を中止する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';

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