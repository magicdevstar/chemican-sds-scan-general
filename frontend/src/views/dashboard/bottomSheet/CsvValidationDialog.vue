<template>
  <v-dialog
    v-model="model"
    width="500"
    @keydown.esc="closeDialog"
    @click:outside="closeDialog"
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
            }}件のSDSファイルに以下の更新が適用されます。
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
          <v-btn color="cancel" text @click="handleCancelClick">戻る</v-btn>
          <v-spacer></v-spacer>
          <template>
            <v-btn color="cancel" text @click="handleCancelClick"
              >キャンセル</v-btn
            >
            <v-btn color="primary" text @click="handleExecuteClick"
              >実行する</v-btn
            >
          </template>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { computed } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';

const props = defineProps({
  value: {
    type: Boolean,
  },
  totalChangedNumber: {
    type: Number,
    default: false,
    required: false,
  },
  nameChangedNumber: {
    type: Number,
    default: false,
    required: false,
  },
  riskAssessDateChangedNumber: {
    type: Number,
    default: false,
    required: false,
  },
  supplierConfirmationDateChangedNumber: {
    type: Number,
    default: false,
    required: false,
  },
  departmentChangedNumber: {
    type: Number,
    default: false,
    required: false,
  },
  tagChangedNumber: {
    type: Number,
    default: false,
    required: false,
  },
  productCodeChangedNumber: {
    type: Number,
    default: false,
    required: false,
  },
});

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'uploadCSV', value: boolean): void;
}>();

const model = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const closeDialog = () => {
  model.value = false;
};

const handleExecuteClick = () => {
  emit('uploadCSV', true);
  closeDialog();
};

const handleCancelClick = () => {
  closeDialog();
};
</script>
