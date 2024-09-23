import { CompanySdsesFilter } from '@/interfaces/api/general/company';
import { Sds } from '@/interfaces/model/general/sds';
import { StatusId } from '@/lib/enum';
import store from '@/store';
import { dispatchGetCompanySdsesAsExcel } from '@/store/main/actionsMain';
import { Ref, ref } from 'vue';

export type ExportSdsesTarget = 'all' | 'selected';
export type ExportSdsesType = 'normal' | 'simple';
export type ExportSdsesCharacterCode = 'utf-8' | 'shift-jis';

type UseSdsExport = {
  exportSdsesTarget: Ref<ExportSdsesTarget | undefined>;
  exportSdsesType: Ref<ExportSdsesType | undefined>;
  exportSdsesCharacterCode: Ref<ExportSdsesCharacterCode>;
  validateExportSdses: () => string | null;
  exportSelectedSds: () => ReturnType<typeof dispatchGetCompanySdsesAsExcel>;
};

export const useSdsExport = (
  selectedSdses: Sds[],
  sdsesFilter: CompanySdsesFilter,
): UseSdsExport => {
  const exportSdsesTarget = ref<ExportSdsesTarget>();
  const exportSdsesType = ref<ExportSdsesType>();
  const exportSdsesCharacterCode = ref<ExportSdsesCharacterCode>('utf-8');

  const exportSelectedSds = async () => {
    const selectedSdsesUuid = selectedSdses.map((sds) => sds.uuid);
    
    return await dispatchGetCompanySdsesAsExcel(store, {
      companyId: store.state.main.company.uuid,
      data: {
        ...sdsesFilter,
        export_type: exportSdsesType.value as Required<ExportSdsesType>,
        export_character_code: exportSdsesCharacterCode.value,
        sds_uuid_list: exportSdsesTarget.value === 'selected' ? selectedSdsesUuid : undefined,
        status_id_list: [StatusId.SECOND_CHECK_DONE.value],
      },
    });
  };

  const validateExportSdses = (): string | null => {
    if (!exportSdsesTarget.value) {
      return 'エクスポート対象を指定してください';
    }

    if (!exportSdsesType.value) {
      return 'エクスポート種別を指定してください';
    }

    return null;
  };

  return {
    exportSdsesTarget,
    exportSdsesType,
    exportSdsesCharacterCode,
    validateExportSdses,
    exportSelectedSds,
  };
};