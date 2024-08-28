<template>
  <v-dialog
    v-model="visible"
    width="500"
    @click:outside="handleCloseAction"
    @keydown.esc="handleCloseAction"
  >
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
              <v-radio value="selected" :disabled="selectedSdses.length === 0">
                <template #label>
                  選択した{{ selectedSdses.length }}件のSDS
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
              <v-radio value="csv" label="通常CSVエクスポート"></v-radio>
              <v-radio
                class="mt-2"
                value="simple"
                label="CREATE SIMPLEエクスポート"
              ></v-radio>
            </v-radio-group>
          </div>
          <div v-if="exportType === 'csv'">
            <p class="mb-0 font-weight-bold">エクスポート形式</p>
            <v-radio-group
              row
              :value="exportFormat"
              class="mt-0 d-flex ga-2"
              @change="updateExportFormat"
            >
              <v-radio value="sds" label="SDS単位"></v-radio>
              <v-radio value="product" label="製品単位"></v-radio>
              <v-radio value="chemical" label="化学物質単位"></v-radio>
            </v-radio-group>
          </div>
          <div v-if="exportType === 'csv' || exportType === 'simple'">
            <p class="mb-0 font-weight-bold">エクスポート文字コード</p>
            <v-radio-group
              row
              :value="exportCharacterCode"
              class="mt-0"
              @change="updateExportCharacterCode"
            >
              <v-radio value="utf-8" label="UTF-8"></v-radio>
              <v-radio value="shift-jis" label="Shift-JIS"></v-radio>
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
          @click="handleCloseAction"
        >
          キャンセル
        </v-btn>
        <v-btn
          color="primary"
          class="font-weight-bold"
          text
          @click="handleExportAction"
        >
          実行する
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { ref, computed, PropType } from 'vue';
import { store } from '@/store/index';
import { commitAddNotification } from '@/store/main/mutations';
import { dispatchGetCompanySdsesAsExcel } from '@/store/main/actionsMain';
import { StatusId } from '@/lib/enum';
import { SdsTable } from '@/views/composables/main/general/useSds';

type ExportTarget = 'all' | 'selected';
type ExportType = 'normal' | 'csv' | 'simple';
type ExportFormat = 'sds' | 'product' | 'chemical';
type ExportCharacterCode = 'utf-8' | 'shift-jis';

const props = defineProps({
  isOpen: {
    type: Boolean,
    required: true,
  },
  selectedSdses: {
    type: Array as PropType<SdsTable[]>,
    required: true,
    default: () => [],
  },
  isExporting: {
    type: Boolean,
    default: false,
  },
});

const emits = defineEmits<{
  (e: 'closeDialog'): void;
  (e: 'update:isExporting', isExporting: boolean): void;
}>();

const exportTarget = ref<ExportTarget>();
const exportType = ref<ExportType>();
const exportFormat = ref<ExportFormat>();
const exportCharacterCode = ref<ExportCharacterCode>('utf-8');

const updateExportTarget = (e: ExportTarget): void => {
  exportTarget.value = e;
};
const updateExportType = (e: ExportType): void => {
  exportType.value = e;
  // エクスポート種別を切り替えたら、形式と文字コードは一旦リセット
  exportFormat.value = undefined;
  exportCharacterCode.value = 'utf-8';
};
const updateExportFormat = (e: ExportFormat): void => {
  exportFormat.value = e;
};
const updateExportCharacterCode = (e: ExportCharacterCode): void => {
  exportCharacterCode.value = e;
};

const exportSelectedSds = async (
  exportTarget: ExportTarget,
  exportType: ExportType,
  exportFormat: ExportFormat | undefined,
  exportCharacterCode: ExportCharacterCode
): Promise<void> => {
  emits('update:isExporting', true);
  const sdsUuidList =
    exportTarget === 'selected'
      ? props.selectedSdses.map((sds) => sds.uuid)
      : undefined;
  const res = await dispatchGetCompanySdsesAsExcel(store, {
    companyId: store.state.main.company.uuid,
    exportType: exportType,
    exportFormat: exportFormat,
    exportCharacterCode: exportCharacterCode,
    statusIdList: [StatusId.SECOND_CHECK_DONE.value],
    sdsUuidList,
  });
  if (res && res.data) {
    commitAddNotification(store, {
      content:
        'エクスポートを受け付けました。お客様のメールアドレスにエクセルファイルへのURLが記載されたメールが届きますので、そちらのURLからEXCELファイルをダウンロードしてください。データ出力には最大で60分程度かかる可能性があります',
      color: 'success',
    });
  }
  emits('update:isExporting', false);
};

const handleExportAction = async () => {
  if (!exportTarget.value) {
    commitAddNotification(store, {
      content: 'エクスポート対象を指定してください',
      color: 'error',
    });
    return;
  }
  if (!exportType.value) {
    commitAddNotification(store, {
      content: 'エクスポート種別を指定してください',
      color: 'error',
    });
    return;
  }
  if (exportType.value === 'csv' && !exportFormat.value) {
    commitAddNotification(store, {
      content: 'エクスポート形式を指定してください',
      color: 'error',
    });
    return;
  }
  if (
    (exportType.value === 'csv' || exportType.value === 'simple') &&
    !exportCharacterCode.value
  ) {
    commitAddNotification(store, {
      content: 'エクスポート文字コードを指定してください',
      color: 'error',
    });
    return;
  }
  try {
    await exportSelectedSds(
      exportTarget.value,
      exportType.value,
      exportFormat.value,
      exportCharacterCode.value
    );
  } catch (e) {
    commitAddNotification(store, {
      content: (e as Error).message,
      color: 'error',
    });
    return;
  }
  emits('closeDialog');
  exportTarget.value = undefined;
  exportType.value = undefined;
};

const handleCloseAction = () => {
  emits('closeDialog');
  exportTarget.value = undefined;
  exportType.value = undefined;
};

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
