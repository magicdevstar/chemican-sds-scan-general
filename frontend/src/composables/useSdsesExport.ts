import { Sds } from '@/interfaces/model/general/sds';
import { StatusId } from '@/lib/enum';
import store from '@/store';
import { dispatchGetCompanySdsesAsExcel } from '@/store/main/actionsMain';
import { ref } from 'vue';

export type ExportSdsesTarget = 'all' | 'selected';
export type ExportSdsesType = 'normal' | 'custom';
export type ExportFileType = 'excel' | 'csv' | 'simple';
export type ExportSdsesFormat = 'sds' | 'product' | 'chemical';
export type ExportSdsesCharacterCode = 'utf-8' | 'shift-jis';

export const useSdsesExport = () => {
  const exportSdsesTarget = ref<ExportSdsesTarget>('all');
  const exportSdsesType = ref<ExportSdsesType>('normal');
  const exportFileType = ref<ExportFileType>();
  const exportSdsesFormat = ref<ExportSdsesFormat>();
  const exportSdsesCharacterCode = ref<ExportSdsesCharacterCode>('utf-8');

  const exportSdses = async (
    selectedSdses: Sds[],
    params,
    is_selected_whole_sdses?: boolean
  ) => {
    const selectedSdsesUuid = selectedSdses.map((sds) => sds.uuid);

    return await dispatchGetCompanySdsesAsExcel(store, {
      companyId: store.state.main.company.uuid,
      data: {
        ...params,
        is_selected_whole_sdses,
        export_type: exportSdsesType.value as Required<ExportSdsesType>,
        export_file: exportFileType.value as Required<ExportFileType>,
        export_format: exportSdsesFormat.value,
        character_code: exportSdsesCharacterCode.value,
        sds_uuid_list:
          exportSdsesTarget.value === 'selected'
            ? selectedSdsesUuid
            : undefined,
        status_id_list: [StatusId.SECOND_CHECK_DONE.value],
      },
    });
  };

  const resetExportSdsesForm = () => {
    exportSdsesTarget.value = 'all';
    exportSdsesType.value = 'normal';
    exportFileType.value = undefined;
    exportSdsesFormat.value = undefined;
    exportSdsesCharacterCode.value = 'utf-8';
  };

  const validateExportSdses = (): string | null => {
    if (!exportSdsesTarget.value) {
      return 'エクスポート対象を指定してください';
    }
    if (!exportSdsesType.value) {
      return 'エクスポート種別を指定してください';
    }
    if (!exportFileType.value) {
      return 'ファイル形式を指定してください';
    }
    if (exportFileType.value === 'csv' && !exportSdsesFormat.value) {
      return 'エクスポート形式を指定してください';
    }
    if (exportFileType.value === 'csv' && !exportSdsesFormat.value) {
      return 'エクスポート形式を指定してください';
    }
    if (
      (exportFileType.value === 'csv' || exportFileType.value === 'simple') &&
      !exportSdsesCharacterCode.value
    ) {
      return 'エクスポート文字コードを指定してください';
    }
    return null;
  };

  return {
    exportSdsesTarget,
    exportSdsesType,
    exportFileType,
    exportSdsesFormat,
    exportSdsesCharacterCode,
    resetExportSdsesForm,
    validateExportSdses,
    exportSdses,
  };
};
