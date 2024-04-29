<template>
  <v-dialog v-model="visible" width="500" @click:outside="emits('closeDialog')">
    <v-card :loading="isExporting" style="color: #000 !important">
      <template slot="progress">
        <v-progress-linear
          color="primary"
          height="10"
          indeterminate
        ></v-progress-linear>
      </template>
      <v-card-title class="text-h5 lighten-2 title">
        分析済みのデータをエクスポートしますか？
      </v-card-title>

      <v-card-text class="py-5">
        ご希望のエクスポート対象と種別を選択し「実行する」をクリックすると、ご自身のメールアドレスにファイルダウンロードURLが記載されたメールが送信されます。

        <v-form ref="exportForm" class="mt-6">
          <div>
            <p class="mb-0 font-weight-bold">エクスポート対象</p>
            <v-radio-group
              row
              :value="exportTarget"
              class="mt-0"
              @change="updateExportTarget"
            >
              <v-radio value="all" label="全てのSDS"></v-radio>
              <v-radio value="selected" :disabled="selectedSdsCount === 0">
                <template #label>
                  選択した{{ selectedSdsCount }}件のSDS
                </template></v-radio
              >
            </v-radio-group>
          </div>
          <div>
            <p class="mb-0 font-weight-bold">エクスポート種別</p>
            <v-radio-group
              row
              :value="exportType"
              class="mt-0"
              @change="updateExportType"
            >
              <v-radio value="normal" label="通常エクスポート"></v-radio>
              <v-radio
                value="simple"
                label="CREATE SIMPLEエクスポート"
                :disabled="true"
              ></v-radio>
            </v-radio-group>
          </div>
        </v-form>
        <p class="caution">
          ※ステータスが「分析完了」「編集中」「完了」のみデータがエクスポートされます。（分析中のデータはエクスポートされません）
          <br />
          ※データ出力には最大で60分程度かかる可能性があります。
        </p>
      </v-card-text>

      <v-divider></v-divider>

      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn
          class="font-weight-bold"
          color="cancel"
          text
          @click="emits('closeDialog')"
        >
          キャンセル
        </v-btn>
        <v-btn
          color="primary"
          class="font-weight-bold"
          text
          @click="emits('exportToExcel')"
        >
          実行する
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';

const props = defineProps({
  isOpen: {
    type: Boolean,
    required: true,
  },
  selectedSdsCount: {
    type: Number,
    default: 0,
  },
  isExporting: {
    type: Boolean,
    default: false,
  },
});

const exportTarget = ref<'all' | 'selected'>();
const exportType = ref<'normal' | 'simple'>();

const updateExportTarget = (e: 'all' | 'selected'): void => {
  exportTarget.value = e;
};
const updateExportType = (e: 'normal' | 'simple'): void => {
  exportType.value = e;
};

const emits = defineEmits<{
  (e: 'exportToExcel'): void;
  (e: 'closeDialog'): void;
  (e: 'update:isExporting', isExporting: boolean): void;
  (e: 'update:exportDialog', exportDialog: boolean): void;
}>();

const visible = computed(() => props.isOpen);
</script>

<style lang="scss" scoped>
.title {
  background-color: #e0e0e0;
}
.theme--light.v-card > .v-card__subtitle,
.theme--light.v-card > .v-card__text {
  color: #000000;
}
.caution {
  color: #ff5252;
  br {
    display: block;
    content: '';
    height: 8px;
  }
}
</style>
