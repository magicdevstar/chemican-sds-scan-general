import { FormItem } from '@/interfaces/lib/model';
import { PlanId, RoleId, StatusId } from '@/lib/enum';

export const inequaritySignListMax = [
  { text: '<, 未満', value: '<' },
  { text: '≦, 以下, max, -', value: '≦' },
  { text: '', value: '' },
];

export const inequaritySignListMin = [
  { text: '<, ~', value: '<' },
  { text: '≦, 以上, min, -', value: '≦' },
  { text: '', value: '' },
];

export const unitList = [
  { text: '%', value: '%' },
  { text: 'ppm', value: 'ppm' },
  { text: 'mg/m3', value: 'mg/m3' },
  { text: '', value: '' },
];

export const prices: Array<FormItem> = [
  {
    value: PlanId.FREE.value,
    text: 'フリープラン',
    disabled: true,
  },
  { value: PlanId.STARTER.value, text: 'スタータープラン' },
  { value: PlanId.GROWTH.value, text: 'グロースプラン' },
  { value: PlanId.BUSINESS.value, text: 'ビジネスプラン' },
  {
    value: PlanId.ENTERPRISE.value,
    text: 'エンタープライズプラン',
  },
];

export const quotations: Array<FormItem> = [
  // { value: PlanId.STARTER.value, text: 'スタータープラン' },
  { value: PlanId.BUSINESS.value, text: 'ビジネスプラン' },
  {
    value: PlanId.ENTERPRISE.value,
    text: 'エンタープライズプラン',
  },
];

export const statusList: Array<FormItem> = [
  {
    value: StatusId.UPLOADING.value,
    text: StatusId.UPLOADING.text,
    disabled: true,
  },
  {
    value: StatusId.ASSORT_DONE.value,
    text: StatusId.ASSORT_DONE.text,
    disabled: true,
  },
  {
    value: StatusId.FIRST_CHECK_PROCESSING.value,
    text: StatusId.FIRST_CHECK_PROCESSING.text,
    disabled: true,
  },
  {
    value: StatusId.SECOND_CHECK_PROCESSING.value,
    text: StatusId.SECOND_CHECK_PROCESSING.text,
    disabled: true,
  },
  {
    value: StatusId.SECOND_CHECK_DONE.value,
    text: StatusId.SECOND_CHECK_DONE.text,
    disabled: true,
  },
  // 現状使われていないものなので、コメントアウト
  // { value: StatusId.PROCESSED.value, text: StatusId.PROCESSED.text },
  // { value: StatusId.COMPLETED.value, text: StatusId.COMPLETED.text },
  { value: StatusId.ERROR.value, text: StatusId.ERROR.text, disabled: true },
];

export const pdfDisplayOptions: Array<Object> = [
  { value: 'none', name: 'なし' },
  { value: 'default', name: '標準' },
  { value: 'max', name: '拡大' },
  { value: 'min', name: '縮小' },
];

export const roleList: Array<FormItem> = [
  { value: RoleId.DEFAULT.value, text: RoleId.DEFAULT.text },
  { value: RoleId.ASSISTANT.value, text: RoleId.ASSISTANT.text },
  { value: RoleId.SUPERVISOR.value, text: RoleId.SUPERVISOR.text },
  { value: RoleId.MANAGER.value, text: RoleId.MANAGER.text },
  { value: RoleId.ADMIN.value, text: RoleId.ADMIN.text },
];

export const signalWordsList: Array<FormItem> = [
  { value: 'なし', text: 'なし' },
  { value: '警告 ; Warning', text: '警告 ; Warning' },
  { value: '危険 ; Danger', text: '危険 ; Danger' },
];

export const textFormList: Array<FormItem> = [{ value: '-', text: '-' }];

export const compositionList: Array<FormItem> = [
  { value: 'なし ; None', text: 'なし ; None' },
  {
    value: '単一製品・化学物質 ; Substance',
    text: '単一製品・化学物質 ; Substance',
  },
  {
    value: '混合物 ; Mixtures (preparation)',
    text: '混合物 ; Mixtures (preparation)',
  },
  {
    value: 'UVCB',
    text: 'UVCB',
  },
];

export const skinProtectionList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: 'あり', text: 'あり' },
];

export const materialNameList: Array<FormItem> = [
  { value: '物質選択なし', text: '物質選択なし' },
];

export const section8ACGIHCateoryList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: 'TLV-TWA', text: 'TLV-TWA' },
  { value: 'TLV-STEL', text: 'TLV-STEL' },
  { value: 'C(Ceiling)', text: 'C(Ceiling)' },
];

export const section8DNELDMELCateoryUserList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: '作業者 ; Worker', text: '作業者 ; Worker' },
  { value: '消費者 ; Consumer', text: '消費者 ; Consumer' },
  { value: 'その他 ; Other', text: 'その他 ; Other' },
];

export const section8DNELDMELCateoryTermList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: 'Long-term', text: 'Long-term' },
  { value: 'Short-term', text: 'Short-term' },
];

export const section8DNELDMELCateoryDustRouteList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: '経皮 ; Dermal', text: '経皮 ; Dermal' },
  { value: '吸入 ; Inhalation', text: '吸入 ; Inhalation' },
  { value: '経口 ; Oral', text: '経口 ; Oral' },
  { value: 'その他 ; Other', text: 'その他 ; Other' },
];

export const section8DNELDMELCateoryMeasurementList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: 'Systemic', text: 'Systemic' },
  { value: 'Local', text: 'Local' },
];

export const section8JSOHCategoryConcentrationList: Array<FormItem> = [
  { value: '-', text: '-' },
  {
    value: '許容濃度 ; Allowable Concentration',
    text: '許容濃度 ; Allowable Concentration',
  },
  {
    value: '最大許容濃度 ; Maximum Permissible Concentration ; Ceiling',
    text: '最大許容濃度 ; Maximum Permissible Concentration ; Ceiling',
  },
];

export const section8JSOHCategoryDustList: Array<FormItem> = [
  { value: '-', text: '-' },
  {
    value: '第1種粉塵 ; Class1',
    text: '第1種粉塵 ; Class1',
  },
  {
    value: '第2種粉塵 ; Class2',
    text: '第2種粉塵 ; Class2',
  },
  {
    value: '第3種粉塵 ; Class3',
    text: '第3種粉塵 ; Class3',
  },
];

export const section8JSOHCategoryDustRespirableList: Array<FormItem> = [
  { value: '-', text: '-' },
  {
    value: '吸入性粉じん ; Inhalant',
    text: '吸入性粉じん ; Inhalant',
  },
  {
    value: '総粉じん ; Total',
    text: '総粉じん ; Total',
  },
  {
    value: 'その他 ; Other',
    text: 'その他 ; Other',
  },
];

export const section9FlashPointList: Array<FormItem> = [
  { value: '℃', text: '℃（摂氏）' },
  { value: '℉', text: '℉（華氏）' },
  { value: 'K', text: 'K（ケルビン）' },
];

export const section9BoilingPointList: Array<FormItem> = [
  { value: '℃', text: '℃（摂氏）' },
  { value: '℉', text: '℉（華氏）' },
  { value: 'K', text: 'K（ケルビン）' },
];

export const section9InequarityList: Array<FormItem> = [
  { value: 1, text: 'と等しい(=)' },
  { value: 2, text: '以上(≧)' },
  { value: 3, text: 'より大きい(>)' },
  { value: 4, text: '以下(≦)' },
  { value: 5, text: '未満(<)' },
  { value: 6, text: '以上(≧)、以下(≦)' },
  { value: 7, text: '以上(≧)、未満(<)' },
  { value: 8, text: 'より大きい(>)、以下(≦)' },
  { value: 9, text: 'より大きい(>)、未満(<)' },
];

export const section15TypeList: Array<FormItem> = [
  { value: true, text: '該当する' },
  { value: false, text: '該当しない（非該当）' },
];

export const concentrationUnitList: Array<FormItem> = [
  { value: '%', text: '%' },
];

export const concentrationInequalityList: Array<FormItem> = [
  { value: 1, text: 'と等しい(=)' },
  { value: 2, text: '以上(≧)' },
  { value: 3, text: 'より大きい(>)' },
  { value: 4, text: '以下(≦)' },
  { value: 5, text: '未満(<)' },
  { value: 6, text: '以上(≧)、以下(≦)' },
  { value: 7, text: '以上(≧)、未満(<)' },
  { value: 8, text: 'より大きい(>)、以下(≦)' },
  { value: 9, text: 'より大きい(>)、未満(<)' },
];

export const section2GhsBombList: Array<FormItem> = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  {
    text: '不安定爆発物 ; Unstable Explosive',
    value: '不安定爆発物 ; Unstable Explosive',
  },
  { text: '等級 1.1 ; Division 1.1', value: '等級 1.1 ; Division 1.1' },
  { text: '等級 1.2 ; Division 1.2', value: '等級 1.2 ; Division 1.2' },
  { text: '等級 1.3 ; Division 1.3', value: '等級 1.3 ; Division 1.3' },
  { text: '等級 1.4 ; Division 1.4', value: '等級 1.4 ; Division 1.4' },
  { text: '等級 1.5 ; Division 1.5', value: '等級 1.5 ; Division 1.5' },
  { text: '等級 1.6 ; Division 1.6', value: '等級 1.6 ; Division 1.6' },
];

export const section2GhsFlammableGasesList: Array<FormItem> = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];

export const section2GhsAerosolsList: Array<FormItem> = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];

export const section2GhsOxidizingGasesList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];

export const section2GhsGasesUnderPressureList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '圧縮ガス ; Compressed gas', value: '圧縮ガス ; Compressed gas' },
  { text: '液化ガス ; Liquefied gas', value: '液化ガス ; Liquefied gas' },
  {
    text: '深冷液化ガス ; Refrigerated liquefied gas',
    value: '深冷液化ガス ; Refrigerated liquefied gas',
  },
  { text: '溶解ガス ; Dissolved gas', value: '溶解ガス ; Dissolved gas' },
];

export const section2GhsFlammableLiquidsList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
];
export const section2GhsFlammableSolidsList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsSelfReactiveList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: 'タイプ A ; TypeA', value: 'タイプ A ; TypeA' },
  { text: 'タイプ B ; TypeB', value: 'タイプ B ; TypeB' },
  { text: 'タイプ C ; TypeC', value: 'タイプ C ; TypeC' },
  { text: 'タイプ D ; TypeD', value: 'タイプ D ; TypeD' },
  { text: 'タイプ E ; TypeE', value: 'タイプ E ; TypeE' },
  { text: 'タイプ F ; TypeF', value: 'タイプ F ; TypeF' },
  { text: 'タイプ G ; TypeG', value: 'タイプ G ; TypeG' },
];
export const section2GhsPyrophoricLiquidsList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];
export const section2GhsPyrophoricSolidsList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];
export const section2GhsSelfHeatingList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsSubstancesAndMixturesList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsOxidizingLiquidsList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsOxidizingSolidsList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsOrganicPeroxidesList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: 'タイプ A ; TypeA', value: 'タイプ A ; TypeA' },
  { text: 'タイプ B ; TypeB', value: 'タイプ B ; TypeB' },
  { text: 'タイプ C ; TypeC', value: 'タイプ C ; TypeC' },
  { text: 'タイプ D ; TypeD', value: 'タイプ D ; TypeD' },
  { text: 'タイプ E ; TypeE', value: 'タイプ E ; TypeE' },
  { text: 'タイプ F ; TypeF', value: 'タイプ F ; TypeF' },
  { text: 'タイプ G ; TypeG', value: 'タイプ G ; TypeG' },
];
export const section2GhsCorrosiveToMetalsList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];
export const section2GhsDesensitizedExplosivesList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
];
export const section2GhsAcuteToxicityOralList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsAcuteToxicityDermalList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsAcuteToxicityInhalationGasesList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsAcuteToxicityInhalationVapoursList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsAcuteToxicityInhalationDustsList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsAcuteToxicityInhalationMistsList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsSkinCorrosionIrritationList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分1A ; Category1A', value: '区分1A ; Category1A' },
  { text: '区分1B ; Category1B', value: '区分1B ; Category1B' },
  { text: '区分1C ; Category1C', value: '区分1C ; Category1C' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsSeriousEyeDamageIrritationList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分2A ; Category2A', value: '区分2A ; Category2A' },
  { text: '区分2B ; Category2B', value: '区分2B ; Category2B' },
];
export const section2GhsRespiratorySensitizationList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分1A ; Category1A', value: '区分1A ; Category1A' },
  { text: '区分1B ; Category1B', value: '区分1B ; Category1B' },
];
export const section2GhsSkinSensitizationList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];
export const section2GhsGermCellMutagenicityList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分1A ; Category1A', value: '区分1A ; Category1A' },
  { text: '区分1B ; Category1B', value: '区分1B ; Category1B' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsCarcinogenicityList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分1A ; Category1A', value: '区分1A ; Category1A' },
  { text: '区分1B ; Category1B', value: '区分1B ; Category1B' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsReproductiveToxicitiesList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分1A ; Category1A', value: '区分1A ; Category1A' },
  { text: '区分1B ; Category1B', value: '区分1B ; Category1B' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsReproductiveHazardsList = [
  { text: '-', value: '-' },
  {
    text: '授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation',
    value:
      '授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation',
  },
  {
    text: '授乳影響 ; Lactation Effects',
    value: '授乳影響 ; Lactation Effects',
  },
  { text: '奇形 ; Malformations', value: '奇形 ; Malformations' },
  { text: '体重減少 ; Weight Loss', value: '体重減少 ; Weight Loss' },
  { text: '水頭症 ; Hydrocephalus', value: '水頭症 ; Hydrocephalus' },
  {
    text: '骨化遅延 ; Ossification Delay',
    value: '骨化遅延 ; Ossification Delay',
  },
  {
    text: '発生への影響 ; Developmental Effects',
    value: '発生への影響 ; Developmental Effects',
  },
  {
    text: '生殖能又は胎児への悪影響のおそれの疑い ; Suspected adverse effects on fertility or fetus',
    value:
      '生殖能又は胎児への悪影響のおそれの疑い ; Suspected adverse effects on fertility or fetus',
  },
  {
    text: '生殖能又は胎児への悪影響のおそれ ; Adverse effects on fertility or fetus',
    value:
      '生殖能又は胎児への悪影響のおそれ ; Adverse effects on fertility or fetus',
  },
];
export const section2GhsSpecificTargetOrganToxicitySingleExposuresList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsSpecificTargetOrganToxicitySingleHazardsList = [
  { text: '-', value: '-' },
  { text: '呼吸器 ; Respiratory Tract', value: '呼吸器 ; Respiratory Tract' },
  {
    text: '呼吸器系 ; Respiratory System',
    value: '呼吸器系 ; Respiratory System',
  },
  { text: '肺 ; Lung', value: '肺 ; Lung' },
  {
    text: '気道刺激性 ; Respiratory Tract Irritation',
    value: '気道刺激性 ; Respiratory Tract Irritation',
  },
  { text: '神経系 ; Nervous System', value: '神経系 ; Nervous System' },
  {
    text: '中枢神経系 ; Central Nervous System',
    value: '中枢神経系 ; Central Nervous System',
  },
  { text: '腎臓 ; Kidney', value: '腎臓 ; Kidney' },
  {
    text: '全身毒性 ; Systemic Toxicity',
    value: '全身毒性 ; Systemic Toxicity',
  },
  { text: '肝臓 ; Liver', value: '肝臓 ; Liver' },
  { text: '血液 ; Blood', value: '血液 ; Blood' },
  { text: '気管支 ; Bronchial', value: '気管支 ; Bronchial' },
  { text: '血液系 ; Blood System', value: '血液系 ; Blood System' },
  { text: '副腎 ; Adrenal Gland', value: '副腎 ; Adrenal Gland' },
  { text: '聴覚器 ; Auditory System', value: '聴覚器 ; Auditory System' },
  {
    text: '自律神経系 ; Autonomic Nervous System',
    value: '自律神経系 ; Autonomic Nervous System',
  },
  {
    text: '血液凝固系 ; Blood Coagulation System',
    value: '血液凝固系 ; Blood Coagulation System',
  },
  {
    text: '造血系 ; Hematopoietic System',
    value: '造血系 ; Hematopoietic System',
  },
  {
    text: '心血管系 ; Cardiovascular System',
    value: '心血管系 ; Cardiovascular System',
  },
  { text: '血管系 ; Vascular System', value: '血管系 ; Vascular System' },
  { text: '骨 ; Bone', value: '骨 ; Bone' },
  { text: '脳 ; Brain', value: '脳 ; Brain' },
  { text: 'じん肺 ; Pneumoconiosis', value: 'じん肺 ; Pneumoconiosis' },
  {
    text: '麻酔性 ; Anesthetic Properties',
    value: '麻酔性 ; Anesthetic Properties',
  },
  {
    text: '麻酔作用 ; Anesthetic Effects',
    value: '麻酔作用 ; Anesthetic Effects',
  },
  {
    text: '麻酔効果 ; Anesthetic Effect',
    value: '麻酔効果 ; Anesthetic Effect',
  },
  {
    text: '骨化遅延 ; Ossification Delay',
    value: '骨化遅延 ; Ossification Delay',
  },
  {
    text: '末梢神経系 ; Peripheral Nervous System',
    value: '末梢神経系 ; Peripheral Nervous System',
  },
  { text: '脾臓 ; Spleen', value: '脾臓 ; Spleen' },
  { text: '吸入 ; Inhalation', value: '吸入 ; Inhalation' },
  { text: '全身 ; Whole body', value: '全身 ; Whole body' },
  { text: '胃 ; Stomach', value: '胃 ; Stomach' },
  { text: '消化器系 ; Digestive system', value: '消化器系 ; Digestive system' },
  { text: '免疫系 ; Immune system', value: '免疫系 ; Immune system' },
  {
    text: '全身毒性 ; Systemic toxicity',
    value: '全身毒性 ; Systemic toxicity',
  },
  {
    text: '全身（吸入） ; Whole body (Inhalation)',
    value: '全身（吸入） ; Whole body (Inhalation)',
  },
  {
    text: '呼吸器（吸入） ; Respiratory Tract (Inhalation)',
    value: '呼吸器（吸入） ; Respiratory Tract (Inhalation)',
  },
  { text: '気道 ; Respiratory tract', value: '気道 ; Respiratory tract' },
  {
    text: '腸間膜リンパ節 ; Mesenteric Lymph Nodes',
    value: '腸間膜リンパ節 ; Mesenteric Lymph Nodes',
  },
  {
    text: '肺（吸入） ; Lung (Inhalation)',
    value: '肺（吸入） ; Lung (Inhalation)',
  },
  { text: '鼻腔 ; Nasal Cavity', value: '鼻腔 ; Nasal Cavity' },
  {
    text: '上気道 ; Upper respiratory tract',
    value: '上気道 ; Upper respiratory tract',
  },
  { text: '神経 ; Nerve', value: '神経 ; Nerve' },
];
export const section2GhsSpecificTargetOrganToxicityRepeatedExposuresList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsSpecificTargetOrganToxicityRepeatedHazardsList = [
  { text: '-', value: '-' },
  { text: '呼吸器 ; Respiratory Tract', value: '呼吸器 ; Respiratory Tract' },
  {
    text: '呼吸器系 ; Respiratory System',
    value: '呼吸器系 ; Respiratory System',
  },
  { text: '肺 ; Lung', value: '肺 ; Lung' },
  {
    text: '気道刺激性 ; Respiratory Tract Irritation',
    value: '気道刺激性 ; Respiratory Tract Irritation',
  },
  { text: '神経系 ; Nervous System', value: '神経系 ; Nervous System' },
  {
    text: '中枢神経系 ; Central Nervous System',
    value: '中枢神経系 ; Central Nervous System',
  },
  { text: '腎臓 ; Kidney', value: '腎臓 ; Kidney' },
  {
    text: '全身毒性 ; Systemic Toxicity',
    value: '全身毒性 ; Systemic Toxicity',
  },
  { text: '肝臓 ; Liver', value: '肝臓 ; Liver' },
  { text: '血液 ; Blood', value: '血液 ; Blood' },
  { text: '気管支 ; Bronchial', value: '気管支 ; Bronchial' },
  { text: '血液系 ; Blood System', value: '血液系 ; Blood System' },
  { text: '副腎 ; Adrenal Gland', value: '副腎 ; Adrenal Gland' },
  { text: '聴覚器 ; Auditory System', value: '聴覚器 ; Auditory System' },
  {
    text: '自律神経系 ; Autonomic Nervous System',
    value: '自律神経系 ; Autonomic Nervous System',
  },
  {
    text: '血液凝固系 ; Blood Coagulation System',
    value: '血液凝固系 ; Blood Coagulation System',
  },
  {
    text: '造血系 ; Hematopoietic System',
    value: '造血系 ; Hematopoietic System',
  },
  {
    text: '心血管系 ; Cardiovascular System',
    value: '心血管系 ; Cardiovascular System',
  },
  { text: '血管系 ; Vascular System', value: '血管系 ; Vascular System' },
  { text: '骨 ; Bone', value: '骨 ; Bone' },
  { text: '脳 ; Brain', value: '脳 ; Brain' },
  { text: 'じん肺 ; Pneumoconiosis', value: 'じん肺 ; Pneumoconiosis' },
  {
    text: '麻酔性 ; Anesthetic Properties',
    value: '麻酔性 ; Anesthetic Properties',
  },
  {
    text: '麻酔作用 ; Anesthetic Effects',
    value: '麻酔作用 ; Anesthetic Effects',
  },
  {
    text: '麻酔効果 ; Anesthetic Effect',
    value: '麻酔効果 ; Anesthetic Effect',
  },
  {
    text: '骨化遅延 ; Ossification Delay',
    value: '骨化遅延 ; Ossification Delay',
  },
  {
    text: '末梢神経系 ; Peripheral Nervous System',
    value: '末梢神経系 ; Peripheral Nervous System',
  },
  { text: '脾臓 ; Spleen', value: '脾臓 ; Spleen' },
];
export const section2GhsAspirationHazardList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsHazardousToTheAquaticEnvironmentAcuteList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsHazardousToTheAquaticEnvironmentLongTermList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
];
export const section2GhsHazardousToTheOzoneLayerList = [
  {
    text: '分類できない・該当データなし ; Classification not possible (No data)',
    value: '-',
  },
  {
    text: '区分外 ; Not classified',
    value: '区分外 ; Not classified',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];

export const section15List = [
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_第一種特定化学物質 ; Class I Specified Chemical Substances',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_第一種特定化学物質 ; Class I Specified Chemical Substances',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '第一種特定化学物質 ; Class I Specified Chemical Substances',
        value: '第一種特定化学物質 ; Class I Specified Chemical Substances',
      },
    ],
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_第二種特定化学物質 ; Class II Specified Chemical Substances',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_第二種特定化学物質 ; Class II Specified Chemical Substances',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '第二種特定化学物質 ; Class II Specified Chemical Substances',
        value: '第二種特定化学物質 ; Class II Specified Chemical Substances',
      },
    ],
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_監視化学物質 ; Monitoring Chemical Substances',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_監視化学物質 ; Monitoring Chemical Substances',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '監視化学物質 ; Monitoring Chemical Substances',
        value: '監視化学物質 ; Monitoring Chemical Substances',
      },
    ],
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_優先評価化学物質 ; Priority Assessment Chemical Substances',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_優先評価化学物質 ; Priority Assessment Chemical Substances',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '優先評価化学物質 ; Priority Assessment Chemical Substances',
        value: '優先評価化学物質 ; Priority Assessment Chemical Substances',
      },
    ],
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_（取消）優先評価化学物質 ; Canceled Priority Assessment Chemical Substances',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_（取消）優先評価化学物質 ; Canceled Priority Assessment Chemical Substances',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '（取消）優先評価化学物質 ; Canceled Priority Assessment Chemical Substances',
        value:
          '（取消）優先評価化学物質 ; Canceled Priority Assessment Chemical Substances',
      },
    ],
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_新規公示化学物質 ; Newly Announced Chemical Substances',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_新規公示化学物質 ; Newly Announced Chemical Substances',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '新規公示化学物質 ; Newly Announced Chemical Substances',
        value: '新規公示化学物質 ; Newly Announced Chemical Substances',
      },
    ],
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_新規公示化学物質（2011年4月1日以降届出） ; Newly Announced Chemical Substances (notified on and after April 1, 2011)',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_新規公示化学物質（2011年4月1日以降届出） ; Newly Announced Chemical Substances (notified on and after April 1, 2011)',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '新規公示化学物質（2011年4月1日以降届出） ; Newly Announced Chemical Substances (notified on and after April 1, 2011)',
        value:
          '新規公示化学物質（2011年4月1日以降届出） ; Newly Announced Chemical Substances (notified on and after April 1, 2011)',
      },
    ],
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_新規公示化学物質（2011年3月31日以前届出） ; Newly Announced Chemical Substances (notified by March 31, 2011)',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_新規公示化学物質（2011年3月31日以前届出） ; Newly Announced Chemical Substances (notified by March 31, 2011)',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '新規公示化学物質（2011年3月31日以前届出） ; Newly Announced Chemical Substances (notified by March 31, 2011)',
        value:
          '新規公示化学物質（2011年3月31日以前届出） ; Newly Announced Chemical Substances (notified by March 31, 2011)',
      },
    ],
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_既存化学物質 ; Existing Chemical Substances',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_既存化学物質 ; Existing Chemical Substances',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '既存化学物質 ; Existing Chemical Substances',
        value: '既存化学物質 ; Existing Chemical Substances',
      },
    ],
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_旧第二種監視化学物質 ; Type II Monitoring Chemical Substances (before amendment)',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_旧第二種監視化学物質 ; Type II Monitoring Chemical Substances (before amendment)',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '旧第二種監視化学物質 ; Type II Monitoring Chemical Substances (before amendment)',
        value:
          '旧第二種監視化学物質 ; Type II Monitoring Chemical Substances (before amendment)',
      },
    ],
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_旧第三種監視化学物質 ; Type III Monitoring Chemical Substances (before amendment)',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_旧第三種監視化学物質 ; Type III Monitoring Chemical Substances (before amendment)',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '旧第三種監視化学物質 ; Type III Monitoring Chemical Substances (before amendment)',
        value:
          '旧第三種監視化学物質 ; Type III Monitoring Chemical Substances (before amendment)',
      },
    ],
  },
  {
    text: '化学物質の審査及び製造等の規制に関する法律 ; 化審法_製造輸入量の届出を要しない物質（届出不要物質） ; Chemical Substances exempted from notification of manufacturing or import amount',
    tag: '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS_製造輸入量の届出を要しない物質（届出不要物質） ; Chemical Substances exempted from notification of manufacturing or import amount',
    value:
      '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS',
    children: [
      {
        text: '製造輸入量の届出を要しない物質（届出不要物質） ; Chemical Substances exempted from notification of manufacturing or import amount',
        value:
          '製造輸入量の届出を要しない物質（届出不要物質） ; Chemical Substances exempted from notification of manufacturing or import amount',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_指定化学物質',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_指定化学物質',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '指定化学物質',
        value: '指定化学物質',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_第一種指定化学物質 ; Class I',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_第一種指定化学物質 ; Class I',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '第一種指定化学物質 ; Class I',
        value: '第一種指定化学物質 ; Class I',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_第二種指定化学物質 ; Class II',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_第二種指定化学物質 ; Class II',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '第二種指定化学物質 ; Class II',
        value: '第二種指定化学物質 ; Class II',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_特定第一種指定化学物質 ; Specified Class I',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_特定第一種指定化学物質 ; Specified Class I',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '特定第一種指定化学物質 ; Specified Class I',
        value: '特定第一種指定化学物質 ; Specified Class I',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_2023年3月31日まで　第一種指定化学物質 ; Class I (notified by March 31, 2023)',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_2023年3月31日まで　第一種指定化学物質 ; Class I (notified by March 31, 2023)',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '2023年3月31日まで　第一種指定化学物質 ; Class I (notified by March 31, 2023)',
        value:
          '2023年3月31日まで　第一種指定化学物質 ; Class I (notified by March 31, 2023)',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_2023年3月31日まで　第二種指定化学物質 ; Class II (notified by March 31, 2023)',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_2023年3月31日まで　第二種指定化学物質 ; Class II (notified by March 31, 2023)',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '2023年3月31日まで　第二種指定化学物質 ; Class II (notified by March 31, 2023)',
        value:
          '2023年3月31日まで　第二種指定化学物質 ; Class II (notified by March 31, 2023)',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_2023年3月31日まで　特定第一種指定化学物質 ; Specified Class I (notified by March 31, 2023)',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_2023年3月31日まで　特定第一種指定化学物質 ; Specified Class I (notified by March 31, 2023)',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '2023年3月31日まで　特定第一種指定化学物質 ; Specified Class I (notified by March 31, 2023)',
        value:
          '2023年3月31日まで　特定第一種指定化学物質 ; Specified Class I (notified by March 31, 2023)',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_2023年4月1日から　第一種指定化学物質 ; Class I (notified on and after April 1, 2023)',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_2023年4月1日から　第一種指定化学物質 ; Class I (notified on and after April 1, 2023)',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '2023年4月1日から　第一種指定化学物質 ; Class I (notified on and after April 1, 2023)',
        value:
          '2023年4月1日から　第一種指定化学物質 ; Class I (notified on and after April 1, 2023)',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_2023年4月1日から　第二種指定化学物質 ; Class II (notified on and after April 1, 2023)',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_2023年4月1日から　第二種指定化学物質 ; Class II (notified on and after April 1, 2023)',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '2023年4月1日から　第二種指定化学物質 ; Class II (notified on and after April 1, 2023)',
        value:
          '2023年4月1日から　第二種指定化学物質 ; Class II (notified on and after April 1, 2023)',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_2023年4月1日から　特定第一種指定化学物質 ; Specified Class I (notified on and after April 1, 2023)',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_2023年4月1日から　特定第一種指定化学物質 ; Specified Class I (notified on and after April 1, 2023)',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '2023年4月1日から　特定第一種指定化学物質 ; Specified Class I (notified on and after April 1, 2023)',
        value:
          '2023年4月1日から　特定第一種指定化学物質 ; Specified Class I (notified on and after April 1, 2023)',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_2023年3月31日まで',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_2023年3月31日まで',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '2023年3月31日まで',
        value: '2023年3月31日まで',
      },
    ],
  },
  {
    text: '化学物質排出把握管理促進法（PRTR） ; 化管法_2023年4月1日から',
    tag: '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR_2023年4月1日から',
    value:
      '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR',
    children: [
      {
        text: '2023年4月1日から',
        value: '2023年4月1日から',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_既存化学物質（名称公表化学物質、新規名称公表化学物質）;Existing Chemical Substances (including Newly Announced Chemical Substances)',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_既存化学物質（名称公表化学物質、新規名称公表化学物質）;Existing Chemical Substances (including Newly Announced Chemical Substances)',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '既存化学物質（名称公表化学物質、新規名称公表化学物質）;Existing Chemical Substances (including Newly Announced Chemical Substances)',
        value:
          '既存化学物質（名称公表化学物質、新規名称公表化学物質）;Existing Chemical Substances (including Newly Announced Chemical Substances)',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_名称公表化学物質 ; Existing Chemical Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_名称公表化学物質 ; Existing Chemical Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '名称公表化学物質 ; Existing Chemical Substances',
        value: '名称公表化学物質 ; Existing Chemical Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_新規名称公表化学物質 ; Newly Announced Chemical Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_新規名称公表化学物質 ; Newly Announced Chemical Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '新規名称公表化学物質 ; Newly Announced Chemical Substances',
        value: '新規名称公表化学物質 ; Newly Announced Chemical Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_製造等が禁止される有害物等 ; Chemical Substances Prohibited to Manufacturing, etc',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_製造等が禁止される有害物等 ; Chemical Substances Prohibited to Manufacturing, etc',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '製造等が禁止される有害物等 ; Chemical Substances Prohibited to Manufacturing, etc',
        value:
          '製造等が禁止される有害物等 ; Chemical Substances Prohibited to Manufacturing, etc',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_製造の許可を受けるべき有害物 ; Chemical Substances Requiring Permission for Manufacture, etc',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_製造の許可を受けるべき有害物 ; Chemical Substances Requiring Permission for Manufacture, etc',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '製造の許可を受けるべき有害物 ; Chemical Substances Requiring Permission for Manufacture, etc',
        value:
          '製造の許可を受けるべき有害物 ; Chemical Substances Requiring Permission for Manufacture, etc',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条 ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条 ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条 ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.',
        value:
          '表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条 ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_第 28 条第３項 健康障害を防止するための指針（がん原性に係る指針対象物質） ; Guidelines for Carcinogenic Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_第 28 条第３項 健康障害を防止するための指針（がん原性に係る指針対象物質） ; Guidelines for Carcinogenic Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '第 28 条第３項 健康障害を防止するための指針（がん原性に係る指針対象物質） ; Guidelines for Carcinogenic Substances',
        value:
          '第 28 条第３項 健康障害を防止するための指針（がん原性に係る指針対象物質） ; Guidelines for Carcinogenic Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_危険物 ; Dangerous Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_危険物 ; Dangerous Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '危険物 ; Dangerous Substances',
        value: '危険物 ; Dangerous Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_危険物_爆発性 ; Dangerous Substances_Explosive',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_危険物_爆発性 ; Dangerous Substances_Explosive',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '危険物_爆発性 ; Dangerous Substances_Explosive',
        value: '危険物_爆発性 ; Dangerous Substances_Explosive',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_危険物_発火性 ; Dangerous Substances_Ignitable',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_危険物_発火性 ; Dangerous Substances_Ignitable',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '危険物_発火性 ; Dangerous Substances_Ignitable',
        value: '危険物_発火性 ; Dangerous Substances_Ignitable',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_危険物_酸化性 ; Dangerous Substances_Oxidizing',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_危険物_酸化性 ; Dangerous Substances_Oxidizing',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '危険物_酸化性 ; Dangerous Substances_Oxidizing',
        value: '危険物_酸化性 ; Dangerous Substances_Oxidizing',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_危険物_引火性 ; Dangerous Substances_Flammable',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_危険物_引火性 ; Dangerous Substances_Flammable',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '危険物_引火性 ; Dangerous Substances_Flammable',
        value: '危険物_引火性 ; Dangerous Substances_Flammable',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_危険物_可燃性ガス ; Dangerous Substances_Flammable Gas',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_危険物_可燃性ガス ; Dangerous Substances_Flammable Gas',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '危険物_可燃性ガス ; Dangerous Substances_Flammable Gas',
        value: '危険物_可燃性ガス ; Dangerous Substances_Flammable Gas',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_特定化学物質障害予防規則（特定化学物質等・特化則） ; Specified Chemical Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_特定化学物質障害予防規則（特定化学物質等・特化則） ; Specified Chemical Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '特定化学物質障害予防規則（特定化学物質等・特化則） ; Specified Chemical Substances',
        value:
          '特定化学物質障害予防規則（特定化学物質等・特化則） ; Specified Chemical Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_特定化学物質障害予防規則（特定化学物質等・特化則）_第一類特定化学物質 ; Specified Chemical Substances_Class I',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_特定化学物質障害予防規則（特定化学物質等・特化則）_第一類特定化学物質 ; Specified Chemical Substances_Class I',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '特定化学物質障害予防規則（特定化学物質等・特化則）_第一類特定化学物質 ; Specified Chemical Substances_Class I',
        value:
          '特定化学物質障害予防規則（特定化学物質等・特化則）_第一類特定化学物質 ; Specified Chemical Substances_Class I',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_特定化学物質障害予防規則（特定化学物質等・特化則）_第二類特定化学物質 ; Specified Chemical Substances_Class II',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_特定化学物質障害予防規則（特定化学物質等・特化則）_第二類特定化学物質 ; Specified Chemical Substances_Class II',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '特定化学物質障害予防規則（特定化学物質等・特化則）_第二類特定化学物質 ; Specified Chemical Substances_Class II',
        value:
          '特定化学物質障害予防規則（特定化学物質等・特化則）_第二類特定化学物質 ; Specified Chemical Substances_Class II',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_特定化学物質障害予防規則（特定化学物質等・特化則）_第三類特定化学物質 ; Specified Chemical Substances_Class III',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_特定化学物質障害予防規則（特定化学物質等・特化則）_第三類特定化学物質 ; Specified Chemical Substances_Class III',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '特定化学物質障害予防規則（特定化学物質等・特化則）_第三類特定化学物質 ; Specified Chemical Substances_Class III',
        value:
          '特定化学物質障害予防規則（特定化学物質等・特化則）_第三類特定化学物質 ; Specified Chemical Substances_Class III',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_有機溶剤中毒予防規則（有機溶剤等・有機則） ; Ordinance on Prevention of Organic Solvent Poisoning',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_有機溶剤中毒予防規則（有機溶剤等・有機則） ; Ordinance on Prevention of Organic Solvent Poisoning',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '有機溶剤中毒予防規則（有機溶剤等・有機則） ; Ordinance on Prevention of Organic Solvent Poisoning',
        value:
          '有機溶剤中毒予防規則（有機溶剤等・有機則） ; Ordinance on Prevention of Organic Solvent Poisoning',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_有機溶剤中毒予防規則（有機溶剤等・有機則）_第一種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class I',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_有機溶剤中毒予防規則（有機溶剤等・有機則）_第一種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class I',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '有機溶剤中毒予防規則（有機溶剤等・有機則）_第一種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class I',
        value:
          '有機溶剤中毒予防規則（有機溶剤等・有機則）_第一種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class I',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_有機溶剤中毒予防規則（有機溶剤等・有機則）_第二種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class II',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_有機溶剤中毒予防規則（有機溶剤等・有機則）_第二種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class II',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '有機溶剤中毒予防規則（有機溶剤等・有機則）_第二種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class II',
        value:
          '有機溶剤中毒予防規則（有機溶剤等・有機則）_第二種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class II',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_有機溶剤中毒予防規則（有機溶剤等・有機則）_第三種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class III',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_有機溶剤中毒予防規則（有機溶剤等・有機則）_第三種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class III',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '有機溶剤中毒予防規則（有機溶剤等・有機則）_第三種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class III',
        value:
          '有機溶剤中毒予防規則（有機溶剤等・有機則）_第三種有機溶剤 ; Ordinance on Prevention of Organic Solvent Poisoning_Class III',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_強い変異原性が認められた化学物質（変異原性:57条の4） ; Strong Mutagenic Chemical Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_強い変異原性が認められた化学物質（変異原性:57条の4） ; Strong Mutagenic Chemical Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '強い変異原性が認められた化学物質（変異原性:57条の4） ; Strong Mutagenic Chemical Substances',
        value:
          '強い変異原性が認められた化学物質（変異原性:57条の4） ; Strong Mutagenic Chemical Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_強い変異原性が認められた化学物質（変異原性:57条の4）_既存化学物質 ; Strong Mutagenic Chemical Substances_Existing Chemical Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_強い変異原性が認められた化学物質（変異原性:57条の4）_既存化学物質 ; Strong Mutagenic Chemical Substances_Existing Chemical Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '強い変異原性が認められた化学物質（変異原性:57条の4）_既存化学物質 ; Strong Mutagenic Chemical Substances_Existing Chemical Substances',
        value:
          '強い変異原性が認められた化学物質（変異原性:57条の4）_既存化学物質 ; Strong Mutagenic Chemical Substances_Existing Chemical Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_強い変異原性が認められた化学物質（変異原性:57条の4）_新規届出化学物質 ; Strong Mutagenic Chemical Substances_Newly Announced Chemical Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_強い変異原性が認められた化学物質（変異原性:57条の4）_新規届出化学物質 ; Strong Mutagenic Chemical Substances_Newly Announced Chemical Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '強い変異原性が認められた化学物質（変異原性:57条の4）_新規届出化学物質 ; Strong Mutagenic Chemical Substances_Newly Announced Chemical Substances',
        value:
          '強い変異原性が認められた化学物質（変異原性:57条の4）_新規届出化学物質 ; Strong Mutagenic Chemical Substances_Newly Announced Chemical Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_変異原性が認められた化学物質（変異原性:57条の5） ; Mutagenic Chemical Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_変異原性が認められた化学物質（変異原性:57条の5） ; Mutagenic Chemical Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '変異原性が認められた化学物質（変異原性:57条の5） ; Mutagenic Chemical Substances',
        value:
          '変異原性が認められた化学物質（変異原性:57条の5） ; Mutagenic Chemical Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_変異原性が認められた化学物質（変異原性:57条の5）既存化学物質 ; Mutagenic Chemical Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_変異原性が認められた化学物質（変異原性:57条の5）既存化学物質 ; Mutagenic Chemical Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '変異原性が認められた化学物質（変異原性:57条の5）既存化学物質 ; Mutagenic Chemical Substances',
        value:
          '変異原性が認められた化学物質（変異原性:57条の5）既存化学物質 ; Mutagenic Chemical Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_変異原性が認められた化学物質（変異原性:57条の5）新規届出化学物質 ; Mutagenic Chemical Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_変異原性が認められた化学物質（変異原性:57条の5）新規届出化学物質 ; Mutagenic Chemical Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '変異原性が認められた化学物質（変異原性:57条の5）新規届出化学物質 ; Mutagenic Chemical Substances',
        value:
          '変異原性が認められた化学物質（変異原性:57条の5）新規届出化学物質 ; Mutagenic Chemical Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_鉛等（鉛中毒予防規則） ; Ordinance on Prevention of Lead Poisoning',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_鉛等（鉛中毒予防規則） ; Ordinance on Prevention of Lead Poisoning',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '鉛等（鉛中毒予防規則） ; Ordinance on Prevention of Lead Poisoning',
        value:
          '鉛等（鉛中毒予防規則） ; Ordinance on Prevention of Lead Poisoning',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_四アルキル鉛等（四アルキル鉛中毒予防規則） ; Ordinance on Prevention of Tetraalkyl Lead Poisoning, etc',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_四アルキル鉛等（四アルキル鉛中毒予防規則） ; Ordinance on Prevention of Tetraalkyl Lead Poisoning, etc',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '四アルキル鉛等（四アルキル鉛中毒予防規則） ; Ordinance on Prevention of Tetraalkyl Lead Poisoning, etc',
        value:
          '四アルキル鉛等（四アルキル鉛中毒予防規則） ; Ordinance on Prevention of Tetraalkyl Lead Poisoning, etc',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_作業環境評価基準で定める管理濃度 ; Administrative Control Levels of Working Environment Evaluation Standards',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_作業環境評価基準で定める管理濃度 ; Administrative Control Levels of Working Environment Evaluation Standards',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '作業環境評価基準で定める管理濃度 ; Administrative Control Levels of Working Environment Evaluation Standards',
        value:
          '作業環境評価基準で定める管理濃度 ; Administrative Control Levels of Working Environment Evaluation Standards',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_粉塵障害防止規則 ; Ordinance on Prevention of Hazards due to Dust',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_粉塵障害防止規則 ; Ordinance on Prevention of Hazards due to Dust',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '粉塵障害防止規則 ; Ordinance on Prevention of Hazards due to Dust',
        value:
          '粉塵障害防止規則 ; Ordinance on Prevention of Hazards due to Dust',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_腐食性液体 ; Corrosive Liquids',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_腐食性液体 ; Corrosive Liquids',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '腐食性液体 ; Corrosive Liquids',
        value: '腐食性液体 ; Corrosive Liquids',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_健康診断対象物質 ; Substances Subject to Medical Examination',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_健康診断対象物質 ; Substances Subject to Medical Examination',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '健康診断対象物質 ; Substances Subject to Medical Examination',
        value: '健康診断対象物質 ; Substances Subject to Medical Examination',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_酸素欠乏症防止規則 ; Ordinance on Prevention of Anoxia',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_酸素欠乏症防止規則 ; Ordinance on Prevention of Anoxia',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '酸素欠乏症防止規則 ; Ordinance on Prevention of Anoxia',
        value: '酸素欠乏症防止規則 ; Ordinance on Prevention of Anoxia',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_事務所衛生基準規則 ; Ordinance on Health Standards in the Office',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_事務所衛生基準規則 ; Ordinance on Health Standards in the Office',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '事務所衛生基準規則 ; Ordinance on Health Standards in the Office',
        value:
          '事務所衛生基準規則 ; Ordinance on Health Standards in the Office',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_リスクアセスメント対象物質 ; Substances requiring Risk Assessment',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_リスクアセスメント対象物質 ; Substances requiring Risk Assessment',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: 'リスクアセスメント対象物質 ; Substances requiring Risk Assessment',
        value:
          'リスクアセスメント対象物質 ; Substances requiring Risk Assessment',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_危険有害化学物質等(規則第24条の14)',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_危険有害化学物質等(規則第24条の14)',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '危険有害化学物質等(規則第24条の14)',
        value: '危険有害化学物質等(規則第24条の14)',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_特定危険有害化学物質等(規則第24条の15)',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_特定危険有害化学物質等(規則第24条の15)',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '特定危険有害化学物質等(規則第24条の15)',
        value: '特定危険有害化学物質等(規則第24条の15)',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_皮膚吸収性有害物質 ; Skin Absorbable Hazardous Substances',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_皮膚吸収性有害物質 ; Skin Absorbable Hazardous Substances',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: '皮膚吸収性有害物質 ; Skin Absorbable Hazardous Substances',
        value: '皮膚吸収性有害物質 ; Skin Absorbable Hazardous Substances',
      },
    ],
  },
  {
    text: '労働安全衛生法 ; 安衛法 | 労安法_がん原性物質（作業記録等の30年保存対象物質） ; Carcinogenicity',
    tag: '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL_がん原性物質（作業記録等の30年保存対象物質） ; Carcinogenicity',
    value:
      '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL',
    children: [
      {
        text: 'がん原性物質（作業記録等の30年保存対象物質） ; Carcinogenicity',
        value: 'がん原性物質（作業記録等の30年保存対象物質） ; Carcinogenicity',
      },
    ],
  },
  {
    text: '毒物及び劇物取締法 ; 毒劇法',
    tag: '毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -',
    value:
      '毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -',
  },
  {
    text: '毒物及び劇物取締法 ; 毒劇法_毒物 ; Poisonous Substances',
    tag: '毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -_毒物 ; Poisonous Substances',
    value:
      '毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -',
    children: [
      {
        text: '毒物 ; Poisonous Substances',
        value: '毒物 ; Poisonous Substances',
      },
    ],
  },
  {
    text: '毒物及び劇物取締法 ; 毒劇法_劇物 ; Deleterious Substances',
    tag: '毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -_劇物 ; Deleterious Substances',
    value:
      '毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -',
    children: [
      {
        text: '劇物 ; Deleterious Substances',
        value: '劇物 ; Deleterious Substances',
      },
    ],
  },
  {
    text: '毒物及び劇物取締法 ; 毒劇法_特定毒物 ; Specified Poisonous Substances',
    tag: '毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -_特定毒物 ; Specified Poisonous Substances',
    value:
      '毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -',
    children: [
      {
        text: '特定毒物 ; Specified Poisonous Substances',
        value: '特定毒物 ; Specified Poisonous Substances',
      },
    ],
  },
  {
    text: '毒物及び劇物取締法 ; 毒劇法_有機シアン化合物から除かれるもの ; Substances Excluded from Organic Cyanide Compounds',
    tag: '毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -_有機シアン化合物から除かれるもの ; Substances Excluded from Organic Cyanide Compounds',
    value:
      '毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -',
    children: [
      {
        text: '有機シアン化合物から除かれるもの ; Substances Excluded from Organic Cyanide Compounds',
        value:
          '有機シアン化合物から除かれるもの ; Substances Excluded from Organic Cyanide Compounds',
      },
    ],
  },
  {
    text: '消防法',
    tag: '消防法 ; - ; Fire Service Act ; -',
    value: '消防法 ; - ; Fire Service Act ; -',
  },
  {
    text: '消防法_第1類 ; Category1',
    tag: '消防法 ; - ; Fire Service Act ; -_第1類 ; Category1',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第1類 ; Category1',
        value: '第1類 ; Category1',
      },
    ],
  },
  {
    text: '消防法_第1類 ; Category1_酸化性固体 ; Oxidizing Solids',
    tag: '消防法 ; - ; Fire Service Act ; -_第1類 ; Category1_酸化性固体 ; Oxidizing Solids',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第1類 ; Category1',
        value: '第1類 ; Category1',
        children: [
          {
            text: '酸化性固体 ; Oxidizing Solids',
            value: '酸化性固体 ; Oxidizing Solids',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第1類 ; Category1_酸化性固体_第1種 ; Oxidizing Solids_Class1',
    tag: '消防法 ; - ; Fire Service Act ; -_第1類 ; Category1_酸化性固体_第1種 ; Oxidizing Solids_Class1',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第1類 ; Category1',
        value: '第1類 ; Category1',
        children: [
          {
            text: '酸化性固体_第1種 ; Oxidizing Solids_Class1',
            value: '酸化性固体_第1種 ; Oxidizing Solids_Class1',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第1類 ; Category1_酸化性固体_第2種 ; Oxidizing Solids_Class2',
    tag: '消防法 ; - ; Fire Service Act ; -_第1類 ; Category1_酸化性固体_第2種 ; Oxidizing Solids_Class2',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第1類 ; Category1',
        value: '第1類 ; Category1',
        children: [
          {
            text: '酸化性固体_第2種 ; Oxidizing Solids_Class2',
            value: '酸化性固体_第2種 ; Oxidizing Solids_Class2',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第1類 ; Category1_酸化性固体_第3種 ; Oxidizing Solids_Class3',
    tag: '消防法 ; - ; Fire Service Act ; -_第1類 ; Category1_酸化性固体_第3種 ; Oxidizing Solids_Class3',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第1類 ; Category1',
        value: '第1類 ; Category1',
        children: [
          {
            text: '酸化性固体_第3種 ; Oxidizing Solids_Class3',
            value: '酸化性固体_第3種 ; Oxidizing Solids_Class3',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第2類 ; Category2',
    tag: '消防法 ; - ; Fire Service Act ; -_第2類 ; Category2',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第2類 ; Category2',
        value: '第2類 ; Category2',
      },
    ],
  },
  {
    text: '消防法_第2類 ; Category2_可燃性固体 ; Flammable Solids',
    tag: '消防法 ; - ; Fire Service Act ; -_第2類 ; Category2_可燃性固体 ; Flammable Solids',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第2類 ; Category2',
        value: '第2類 ; Category2',
        children: [
          {
            text: '可燃性固体 ; Flammable Solids',
            value: '可燃性固体 ; Flammable Solids',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第2類 ; Category2_可燃性固体_第1種 ; Flammable Solids_Class1',
    tag: '消防法 ; - ; Fire Service Act ; -_第2類 ; Category2_可燃性固体_第1種 ; Flammable Solids_Class1',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第2類 ; Category2',
        value: '第2類 ; Category2',
        children: [
          {
            text: '可燃性固体_第1種 ; Flammable Solids_Class1',
            value: '可燃性固体_第1種 ; Flammable Solids_Class1',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第2類 ; Category2_可燃性固体_第2種 ; Flammable Solids_Class2',
    tag: '消防法 ; - ; Fire Service Act ; -_第2類 ; Category2_可燃性固体_第2種 ; Flammable Solids_Class2',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第2類 ; Category2',
        value: '第2類 ; Category2',
        children: [
          {
            text: '可燃性固体_第2種 ; Flammable Solids_Class2',
            value: '可燃性固体_第2種 ; Flammable Solids_Class2',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第3類 ; Category3',
    tag: '消防法 ; - ; Fire Service Act ; -_第3類 ; Category3',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第3類 ; Category3',
        value: '第3類 ; Category3',
      },
    ],
  },
  {
    text: '消防法_第3類 ; Category3_自然発火性及び禁水性物質 ; Pyrophoric And Water-Prohibiting Substances',
    tag: '消防法 ; - ; Fire Service Act ; -_第3類 ; Category3_自然発火性及び禁水性物質 ; Pyrophoric And Water-Prohibiting Substances',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第3類 ; Category3',
        value: '第3類 ; Category3',
        children: [
          {
            text: '自然発火性及び禁水性物質 ; Pyrophoric And Water-Prohibiting Substances',
            value:
              '自然発火性及び禁水性物質 ; Pyrophoric And Water-Prohibiting Substances',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第3類 ; Category3_自然発火性及び禁水性物質_第1種 ; Pyrophoric And Water-Prohibiting Substances_Class1',
    tag: '消防法 ; - ; Fire Service Act ; -_第3類 ; Category3_自然発火性及び禁水性物質_第1種 ; Pyrophoric And Water-Prohibiting Substances_Class1',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第3類 ; Category3',
        value: '第3類 ; Category3',
        children: [
          {
            text: '自然発火性及び禁水性物質_第1種 ; Pyrophoric And Water-Prohibiting Substances_Class1',
            value:
              '自然発火性及び禁水性物質_第1種 ; Pyrophoric And Water-Prohibiting Substances_Class1',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第3類 ; Category3_自然発火性及び禁水性物質_第2種 ; Pyrophoric And Water-Prohibiting Substances_Class2',
    tag: '消防法 ; - ; Fire Service Act ; -_第3類 ; Category3_自然発火性及び禁水性物質_第2種 ; Pyrophoric And Water-Prohibiting Substances_Class2',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第3類 ; Category3',
        value: '第3類 ; Category3',
        children: [
          {
            text: '自然発火性及び禁水性物質_第2種 ; Pyrophoric And Water-Prohibiting Substances_Class2',
            value:
              '自然発火性及び禁水性物質_第2種 ; Pyrophoric And Water-Prohibiting Substances_Class2',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第3類 ; Category3_自然発火性及び禁水性物質_第3種 ; Pyrophoric And Water-Prohibiting Substances_Class3',
    tag: '消防法 ; - ; Fire Service Act ; -_第3類 ; Category3_自然発火性及び禁水性物質_第3種 ; Pyrophoric And Water-Prohibiting Substances_Class3',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第3類 ; Category3',
        value: '第3類 ; Category3',
        children: [
          {
            text: '自然発火性及び禁水性物質_第3種 ; Pyrophoric And Water-Prohibiting Substances_Class3',
            value:
              '自然発火性及び禁水性物質_第3種 ; Pyrophoric And Water-Prohibiting Substances_Class3',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体 ; Flammable Liquids',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体 ; Flammable Liquids',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体 ; Flammable Liquids',
            value: '引火性液体 ; Flammable Liquids',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_特殊引火物 ; Flammable Liquids_Special Inflammable Materials',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_特殊引火物 ; Flammable Liquids_Special Inflammable Materials',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_特殊引火物 ; Flammable Liquids_Special Inflammable Materials',
            value:
              '引火性液体_特殊引火物 ; Flammable Liquids_Special Inflammable Materials',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第1石油類 ; Flammable Liquids_Class I Petroleums',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第1石油類 ; Flammable Liquids_Class I Petroleums',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第1石油類 ; Flammable Liquids_Class I Petroleums',
            value:
              '引火性液体_第1石油類 ; Flammable Liquids_Class I Petroleums',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第1石油類_非水溶性 ; Flammable Liquids_Class I Petroleums_Water-Insoluble',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第1石油類_非水溶性 ; Flammable Liquids_Class I Petroleums_Water-Insoluble',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第1石油類_非水溶性 ; Flammable Liquids_Class I Petroleums_Water-Insoluble',
            value:
              '引火性液体_第1石油類_非水溶性 ; Flammable Liquids_Class I Petroleums_Water-Insoluble',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第1石油類_水溶性 ; Flammable Liquids_Class I Petroleums_Water-Soluble',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第1石油類_水溶性 ; Flammable Liquids_Class I Petroleums_Water-Soluble',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第1石油類_水溶性 ; Flammable Liquids_Class I Petroleums_Water-Soluble',
            value:
              '引火性液体_第1石油類_水溶性 ; Flammable Liquids_Class I Petroleums_Water-Soluble',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_アルコール類 ; Flammable Liquids_Alcohols',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_アルコール類 ; Flammable Liquids_Alcohols',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_アルコール類 ; Flammable Liquids_Alcohols',
            value: '引火性液体_アルコール類 ; Flammable Liquids_Alcohols',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第2石油類 ; Flammable Liquids_Class II Petroleums',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第2石油類 ; Flammable Liquids_Class II Petroleums',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第2石油類 ; Flammable Liquids_Class II Petroleums',
            value:
              '引火性液体_第2石油類 ; Flammable Liquids_Class II Petroleums',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第2石油類_非水溶性 ; Flammable Liquids_Class II Petroleums_Water-Insoluble',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第2石油類_非水溶性 ; Flammable Liquids_Class II Petroleums_Water-Insoluble',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第2石油類_非水溶性 ; Flammable Liquids_Class II Petroleums_Water-Insoluble',
            value:
              '引火性液体_第2石油類_非水溶性 ; Flammable Liquids_Class II Petroleums_Water-Insoluble',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第2石油類_水溶性 ; Flammable Liquids_Class II Petroleums_Water-Soluble',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第2石油類_水溶性 ; Flammable Liquids_Class II Petroleums_Water-Soluble',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第2石油類_水溶性 ; Flammable Liquids_Class II Petroleums_Water-Soluble',
            value:
              '引火性液体_第2石油類_水溶性 ; Flammable Liquids_Class II Petroleums_Water-Soluble',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第3石油類 ; Flammable Liquids_Class III Petroleums',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第3石油類 ; Flammable Liquids_Class III Petroleums',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第3石油類 ; Flammable Liquids_Class III Petroleums',
            value:
              '引火性液体_第3石油類 ; Flammable Liquids_Class III Petroleums',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第3石油類_非水溶性 ; Flammable Liquids_Class III Petroleums_Water-Insoluble',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第3石油類_非水溶性 ; Flammable Liquids_Class III Petroleums_Water-Insoluble',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第3石油類_非水溶性 ; Flammable Liquids_Class III Petroleums_Water-Insoluble',
            value:
              '引火性液体_第3石油類_非水溶性 ; Flammable Liquids_Class III Petroleums_Water-Insoluble',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第3石油類_水溶性 ; Flammable Liquids_Class III Petroleums_Water-Soluble',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第3石油類_水溶性 ; Flammable Liquids_Class III Petroleums_Water-Soluble',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第3石油類_水溶性 ; Flammable Liquids_Class III Petroleums_Water-Soluble',
            value:
              '引火性液体_第3石油類_水溶性 ; Flammable Liquids_Class III Petroleums_Water-Soluble',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第4石油類 ; Flammable Liquids_Class IV Petroleums',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第4石油類 ; Flammable Liquids_Class IV Petroleums',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第4石油類 ; Flammable Liquids_Class IV Petroleums',
            value:
              '引火性液体_第4石油類 ; Flammable Liquids_Class IV Petroleums',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第4石油類_非水溶性 ; Flammable Liquids_Class IV Petroleums_Water-Insoluble',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第4石油類_非水溶性 ; Flammable Liquids_Class IV Petroleums_Water-Insoluble',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第4石油類_非水溶性 ; Flammable Liquids_Class IV Petroleums_Water-Insoluble',
            value:
              '引火性液体_第4石油類_非水溶性 ; Flammable Liquids_Class IV Petroleums_Water-Insoluble',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_第4石油類_水溶性 ; Flammable Liquids_Class IV Petroleums_Water-Soluble',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_第4石油類_水溶性 ; Flammable Liquids_Class IV Petroleums_Water-Soluble',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_第4石油類_水溶性 ; Flammable Liquids_Class IV Petroleums_Water-Soluble',
            value:
              '引火性液体_第4石油類_水溶性 ; Flammable Liquids_Class IV Petroleums_Water-Soluble',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第4類 ; Category4_引火性液体_動植物油類 ; Flammable Liquids_Oil Extracted From Plants And Animals',
    tag: '消防法 ; - ; Fire Service Act ; -_第4類 ; Category4_引火性液体_動植物油類 ; Flammable Liquids_Oil Extracted From Plants And Animals',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第4類 ; Category4',
        value: '第4類 ; Category4',
        children: [
          {
            text: '引火性液体_動植物油類 ; Flammable Liquids_Oil Extracted From Plants And Animals',
            value:
              '引火性液体_動植物油類 ; Flammable Liquids_Oil Extracted From Plants And Animals',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第5類 ; Category5',
    tag: '消防法 ; - ; Fire Service Act ; -_第5類 ; Category5',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第5類 ; Category5',
        value: '第5類 ; Category5',
      },
    ],
  },
  {
    text: '消防法_第5類 ; Category5_自己反応性物質 ; Self-Reactive Substances',
    tag: '消防法 ; - ; Fire Service Act ; -_第5類 ; Category5_自己反応性物質 ; Self-Reactive Substances',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第5類 ; Category5',
        value: '第5類 ; Category5',
        children: [
          {
            text: '自己反応性物質 ; Self-Reactive Substances',
            value: '自己反応性物質 ; Self-Reactive Substances',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第5類 ; Category5_自己反応性物質_第1種 ; Self-Reactive Substances_Class1',
    tag: '消防法 ; - ; Fire Service Act ; -_第5類 ; Category5_自己反応性物質_第1種 ; Self-Reactive Substances_Class1',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第5類 ; Category5',
        value: '第5類 ; Category5',
        children: [
          {
            text: '自己反応性物質_第1種 ; Self-Reactive Substances_Class1',
            value: '自己反応性物質_第1種 ; Self-Reactive Substances_Class1',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第5類 ; Category5_自己反応性物質_第2種 ; Self-Reactive Substances_Class2',
    tag: '消防法 ; - ; Fire Service Act ; -_第5類 ; Category5_自己反応性物質_第2種 ; Self-Reactive Substances_Class2',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第5類 ; Category5',
        value: '第5類 ; Category5',
        children: [
          {
            text: '自己反応性物質_第2種 ; Self-Reactive Substances_Class2',
            value: '自己反応性物質_第2種 ; Self-Reactive Substances_Class2',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_第6類 ; Category6',
    tag: '消防法 ; - ; Fire Service Act ; -_第6類 ; Category6',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第6類 ; Category6',
        value: '第6類 ; Category6',
      },
    ],
  },
  {
    text: '消防法_第6類 ; Category6_酸化性液体 ; Oxidizing Liquids',
    tag: '消防法 ; - ; Fire Service Act ; -_第6類 ; Category6_酸化性液体 ; Oxidizing Liquids',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '第6類 ; Category6',
        value: '第6類 ; Category6',
        children: [
          {
            text: '酸化性液体 ; Oxidizing Liquids',
            value: '酸化性液体 ; Oxidizing Liquids',
          },
        ],
      },
    ],
  },
  {
    text: '消防法_指定可燃物 ; Specified Combustibles',
    tag: '消防法 ; - ; Fire Service Act ; -_指定可燃物 ; Specified Combustibles',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '指定可燃物 ; Specified Combustibles',
        value: '指定可燃物 ; Specified Combustibles',
      },
    ],
  },
  {
    text: '消防法_貯蔵等の届出を要する物質（法第9条の3） ; Article 9-3 Substances requiring notification of storage',
    tag: '消防法 ; - ; Fire Service Act ; -_貯蔵等の届出を要する物質（法第9条の3） ; Article 9-3 Substances requiring notification of storage',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '貯蔵等の届出を要する物質（法第9条の3） ; Article 9-3 Substances requiring notification of storage',
        value:
          '貯蔵等の届出を要する物質（法第9条の3） ; Article 9-3 Substances requiring notification of storage',
      },
    ],
  },
  {
    text: '消防法_火災予防条例 ; Fire Prevention Ordinance',
    tag: '消防法 ; - ; Fire Service Act ; -_火災予防条例 ; Fire Prevention Ordinance',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '火災予防条例 ; Fire Prevention Ordinance',
        value: '火災予防条例 ; Fire Prevention Ordinance',
      },
    ],
  },
  {
    text: '消防法_非危険物 ; Non-Hazardous Material',
    tag: '消防法 ; - ; Fire Service Act ; -_非危険物 ; Non-Hazardous Material',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '非危険物 ; Non-Hazardous Material',
        value: '非危険物 ; Non-Hazardous Material',
      },
    ],
  },
  {
    text: '消防法_危険等級 I ; Hazard Class 1',
    tag: '消防法 ; - ; Fire Service Act ; -_危険等級 I ; Hazard Class 1',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '危険等級 I ; Hazard Class 1',
        value: '危険等級 I ; Hazard Class 1',
      },
    ],
  },
  {
    text: '消防法_危険等級 II ; Hazard Class 2',
    tag: '消防法 ; - ; Fire Service Act ; -_危険等級 II ; Hazard Class 2',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '危険等級 II ; Hazard Class 2',
        value: '危険等級 II ; Hazard Class 2',
      },
    ],
  },
  {
    text: '消防法_危険等級 III ; Hazard Class 3',
    tag: '消防法 ; - ; Fire Service Act ; -_危険等級 III ; Hazard Class 3',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '危険等級 III ; Hazard Class 3',
        value: '危険等級 III ; Hazard Class 3',
      },
    ],
  },
  {
    text: '消防法_危険等級 - 非該当 ; Non Hazard Class',
    tag: '消防法 ; - ; Fire Service Act ; -_危険等級 - 非該当 ; Non Hazard Class',
    value: '消防法 ; - ; Fire Service Act ; -',
    children: [
      {
        text: '危険等級 - 非該当 ; Non Hazard Class',
        value: '危険等級 - 非該当 ; Non Hazard Class',
      },
    ],
  },
  {
    text: '外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -',
    tag: '外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -',
    value:
      '外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -',
  },
  {
    text: '外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -_輸出貿易管理令別表第 1 の 16 の項 キャッチオール規制 ; Catch-All Controls (Export Trade Control Order Article 1 Appended table 1)',
    tag: '外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -_輸出貿易管理令別表第 1 の 16 の項 キャッチオール規制 ; Catch-All Controls (Export Trade Control Order Article 1 Appended table 1)',
    value:
      '外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -',
    children: [
      {
        text: '輸出貿易管理令別表第 1 の 16 の項 キャッチオール規制 ; Catch-All Controls (Export Trade Control Order Article 1 Appended table 1)',
        value:
          '輸出貿易管理令別表第 1 の 16 の項 キャッチオール規制 ; Catch-All Controls (Export Trade Control Order Article 1 Appended table 1)',
      },
    ],
  },
  {
    text: '外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -_輸出貿易管理令別表第二 輸出の承認 ; Export Trade Control Appended Table 2 (Export Approval)',
    tag: '外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -_輸出貿易管理令別表第二 輸出の承認 ; Export Trade Control Appended Table 2 (Export Approval)',
    value:
      '外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -',
    children: [
      {
        text: '輸出貿易管理令別表第二 輸出の承認 ; Export Trade Control Appended Table 2 (Export Approval)',
        value:
          '輸出貿易管理令別表第二 輸出の承認 ; Export Trade Control Appended Table 2 (Export Approval)',
      },
    ],
  },
  {
    text: 'オゾン層保護法',
    tag: '特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法 ; Act on the Protection of the Ozone Layer through the Control and Other Measures on Specified Substances and Other Substances ; -',
    value:
      '特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法 ; Act on the Protection of the Ozone Layer through the Control and Other Measures on Specified Substances and Other Substances ; -',
  },
  {
    text: 'オゾン層保護法_特定物質 ; Specified substance',
    tag: '特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法 ; Act on the Protection of the Ozone Layer through the Control and Other Measures on Specified Substances and Other Substances ; -_特定物質 ; Specified substance',
    value:
      '特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法 ; Act on the Protection of the Ozone Layer through the Control and Other Measures on Specified Substances and Other Substances ; -',
    ja: '特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法',
    children: [
      {
        text: '特定物質 ; Specified substance',
        value: '特定物質 ; Specified substance',
      },
    ],
  },
  {
    text: 'オゾン層保護法_特定物質代替物質 ; Alternatives',
    tag: '特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法 ; Act on the Protection of the Ozone Layer through the Control and Other Measures on Specified Substances and Other Substances ; -_特定物質代替物質 ; Alternatives',
    value:
      '特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法 ; Act on the Protection of the Ozone Layer through the Control and Other Measures on Specified Substances and Other Substances ; -',
    ja: '特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法',
    children: [
      {
        text: '特定物質代替物質 ; Alternatives',
        value: '特定物質代替物質 ; Alternatives',
      },
    ],
  },
  {
    text: '大気汚染防止法',
    tag: '大気汚染防止法 ; - ; Air Pollution Control Act ; -',
    value: '大気汚染防止法 ; - ; Air Pollution Control Act ; -',
  },
  {
    text: '水質汚濁防止法 ; - ; Water Pollution Prevention Act ; -',
    tag: '水質汚濁防止法 ; - ; Water Pollution Prevention Act ; -',
    value: '水質汚濁防止法 ; - ; Water Pollution Prevention Act ; -',
  },
  {
    text: '土壌汚染対策法 ; - ; Soil Contamination Countermeasures Act ; -',
    tag: '土壌汚染対策法 ; - ; Soil Contamination Countermeasures Act ; -',
    value: '土壌汚染対策法 ; - ; Soil Contamination Countermeasures Act ; -',
  },
  {
    text: '食品衛生法 ; - ; Food Sanitation Act ; -',
    tag: '食品衛生法 ; - ; Food Sanitation Act ; -',
    value: '食品衛生法 ; - ; Food Sanitation Act ; -',
  },
  {
    text: '海洋汚染等及び海上災害の防止に関する法律 ; 海洋汚染防止法 ; Act on Prevention of Marine Pollution and Maritime Disaster ; -',
    tag: '海洋汚染等及び海上災害の防止に関する法律 ; 海洋汚染防止法 ; Act on Prevention of Marine Pollution and Maritime Disaster ; -',
    value:
      '海洋汚染等及び海上災害の防止に関する法律 ; 海洋汚染防止法 ; Act on Prevention of Marine Pollution and Maritime Disaster ; -',
    ja: '海洋汚染等及び海上災害の防止に関する法律 ; 海洋汚染防止法',
  },
  {
    text: '船舶安全法',
    tag: '船舶安全法 ; - ; Ship Safety Law ; -',
    value: '船舶安全法 ; - ; Ship Safety Law ; -',
    ja: '船舶安全法 ; -',
  },
  {
    text: '船舶安全法_危険物船舶運送及び貯蔵規則（危規則）；Regulations for the Carriage and Storage of Dangerous Goods in Ship',
    tag: '船舶安全法 ; - ; Ship Safety Law ; -_危険物船舶運送及び貯蔵規則（危規則）；Regulations for the Carriage and Storage of Dangerous Goods in Ship',
    value: '船舶安全法 ; - ; Ship Safety Law ; -',
    ja: '船舶安全法 ; -',
    children: [
      {
        text: '危険物船舶運送及び貯蔵規則（危規則）；Regulations for the Carriage and Storage of Dangerous Goods in Ship',
        value:
          '危険物船舶運送及び貯蔵規則（危規則）；Regulations for the Carriage and Storage of Dangerous Goods in Ship',
      },
    ],
  },
  {
    text: '航空法 ; - ; Civil Aeronautics Act ; -',
    tag: '航空法 ; - ; Civil Aeronautics Act ; -',
    value: '航空法 ; - ; Civil Aeronautics Act ; -',
    ja: '航空法 ; -',
  },
  {
    text: '港則法  ; - ; Port Regulations Act ; -',
    tag: '港則法  ; - ; Port Regulations Act ; -',
    value: '港則法  ; - ; Port Regulations Act ; -',
    ja: '港則法  ; -',
  },
  {
    text: '廃棄物の処理及び清掃に関する法律 ; 廃棄物処理法 | 廃掃法 ; Waste Management and Public Cleansing Act ; -',
    tag: '廃棄物の処理及び清掃に関する法律 ; 廃棄物処理法 | 廃掃法 ; Waste Management and Public Cleansing Act ; -',
    value:
      '廃棄物の処理及び清掃に関する法律 ; 廃棄物処理法 | 廃掃法 ; Waste Management and Public Cleansing Act ; -',
  },
  {
    text: '化学兵器の禁止及び特定物質の規制等に関する法律 ; 化学兵器禁止法 ; Act on Prohibition of Chemical Weapons and Control, etc. of Specific Chemicals ; -',
    tag: '化学兵器の禁止及び特定物質の規制等に関する法律 ; 化学兵器禁止法 ; Act on Prohibition of Chemical Weapons and Control, etc. of Specific Chemicals ; -',
    value:
      '化学兵器の禁止及び特定物質の規制等に関する法律 ; 化学兵器禁止法 ; Act on Prohibition of Chemical Weapons and Control, etc. of Specific Chemicals ; -',
    ja: '化学兵器の禁止及び特定物質の規制等に関する法律 ; 化学兵器禁止法',
  },
  {
    text: '有害物質を含有する家庭用品の規制に関する法律 ; 家庭用品規制法 ; Act on the Control of Household Products Containing Harmful Substances ; -',
    tag: '有害物質を含有する家庭用品の規制に関する法律 ; 家庭用品規制法 ; Act on the Control of Household Products Containing Harmful Substances ; -',
    value:
      '有害物質を含有する家庭用品の規制に関する法律 ; 家庭用品規制法 ; Act on the Control of Household Products Containing Harmful Substances ; -',
  },
  {
    text: '高圧ガス保安法 ; - ; High Pressure Gas Safety Act ; -',
    tag: '高圧ガス保安法 ; - ; High Pressure Gas Safety Act ; -',
    value: '高圧ガス保安法 ; - ; High Pressure Gas Safety Act ; -',
    ja: '高圧ガス保安法 ; -',
  },
  {
    text: 'じん肺法 ; - ; The Pneumoconiosis Law ; -',
    tag: 'じん肺法 ; - ; The Pneumoconiosis Law ; -',
    value: 'じん肺法 ; - ; The Pneumoconiosis Law ; -',
    ja: 'じん肺法 ; -',
  },
  {
    text: 'アルコール事業法 ; - ; Ethanol Business Act ; -',
    tag: 'アルコール事業法 ; - ; Ethanol Business Act ; -',
    value: 'アルコール事業法 ; - ; Ethanol Business Act ; -',
    ja: 'アルコール事業法 ; -',
  },
  {
    text: '酒税法 ; - ; Liquor Tax Law ; -',
    tag: '酒税法 ; - ; Liquor Tax Law ; -',
    value: '酒税法 ; - ; Liquor Tax Law ; -',
    ja: '酒税法 ; -',
  },
  {
    text: '地球温暖化対策の推進に関わる法律 ; - ; Act on Promotion of Global Warming Countermeasures ; -',
    tag: '地球温暖化対策の推進に関わる法律 ; - ; Act on Promotion of Global Warming Countermeasures ; -',
    value:
      '地球温暖化対策の推進に関わる法律 ; - ; Act on Promotion of Global Warming Countermeasures ; -',
    ja: '地球温暖化対策の推進に関わる法律 ; -',
  },
  {
    text: '水道法 ; - ; Water Supply Act ; -',
    tag: '水道法 ; - ; Water Supply Act ; -',
    value: '水道法 ; - ; Water Supply Act ; -',
  },
  {
    text: '下水道法 ; - ; Sewerage Act ; -',
    tag: '下水道法 ; - ; Sewerage Act ; -',
    value: '下水道法 ; - ; Sewerage Act ; -',
  },
  {
    text: '労働基準法 ; - ; Labor Standards Act ; -',
    tag: '労働基準法 ; - ; Labor Standards Act ; -',
    value: '労働基準法 ; - ; Labor Standards Act ; -',
    ja: '労働基準法 ; -',
  },
  {
    text: '道路法 ; - ; Road Act ; -',
    tag: '道路法 ; - ; Road Act ; -',
    value: '道路法 ; - ; Road Act ; -',
    ja: '道路法 ; -',
  },
  {
    text: '特定有害廃棄物輸出入規制法（バーゼル法） ; - ; Act on Control of Export, Import and Others of Specified Hazardous Wastes and Other Wastes ; -',
    tag: '特定有害廃棄物輸出入規制法（バーゼル法） ; - ; Act on Control of Export, Import and Others of Specified Hazardous Wastes and Other Wastes ; -',
    value:
      '特定有害廃棄物輸出入規制法（バーゼル法） ; - ; Act on Control of Export, Import and Others of Specified Hazardous Wastes and Other Wastes ; -',
    ja: '特定有害廃棄物輸出入規制法（バーゼル法） ; -',
  },
  {
    text: '農薬取締法 ; - ; Order for Enforcement of the Agricultural Chemicals Regulation Act ; -',
    tag: '農薬取締法 ; - ; Order for Enforcement of the Agricultural Chemicals Regulation Act ; -',
    value:
      '農薬取締法 ; - ; Order for Enforcement of the Agricultural Chemicals Regulation Act ; -',
    ja: '農薬取締法 ; -',
  },
  {
    text: '悪臭防止法 ; - ; Offensive Odor Control Act ; -',
    tag: '悪臭防止法 ; - ; Offensive Odor Control Act ; -',
    value: '悪臭防止法 ; - ; Offensive Odor Control Act ; -',
    ja: '悪臭防止法 ; -',
  },
  {
    text: '医薬品医療機器等法 ; 薬機法 ; Pharmaceutical and Medical Device Act ; PMD Act',
    tag: '医薬品医療機器等法 ; 薬機法 ; Pharmaceutical and Medical Device Act ; PMD Act',
    value:
      '医薬品医療機器等法 ; 薬機法 ; Pharmaceutical and Medical Device Act ; PMD Act',
    ja: '医薬品医療機器等法 ; 薬機法',
  },
  {
    text: '火薬類取締法 ; - ; Explosives Control Act ; -',
    tag: '火薬類取締法 ; - ; Explosives Control Act ; -',
    value: '火薬類取締法 ; - ; Explosives Control Act ; -',
    ja: '火薬類取締法 ; -',
  },
  {
    text: '麻薬及び向精神薬取締法 ; - ; Narcotics and Psychotropics Control Act ; -',
    tag: '麻薬及び向精神薬取締法 ; - ; Narcotics and Psychotropics Control Act ; -',
    value:
      '麻薬及び向精神薬取締法 ; - ; Narcotics and Psychotropics Control Act ; -',
    ja: '麻薬及び向精神薬取締法 ; -',
  },
  {
    text: '覚せい剤取締法 ; - ; Stimulants Control Act ; -',
    tag: '覚せい剤取締法 ; - ; Stimulants Control Act ; -',
    value: '覚せい剤取締法 ; - ; Stimulants Control Act ; -',
    ja: '覚せい剤取締法 ; -',
  },
  {
    text: '地球温暖化対策推進法 ; - ; Act on Promotion of Global Warming Countermeasures ; -',
    tag: '地球温暖化対策推進法 ; - ; Act on Promotion of Global Warming Countermeasures ; -',
    value:
      '地球温暖化対策推進法 ; - ; Act on Promotion of Global Warming Countermeasures ; -',
    ja: '地球温暖化対策推進法 ; -',
  },
  {
    text: '日本農林規格等に関する法律 ; JAS法 ; Japanese Agricultural Standard ; JAS',
    tag: '日本農林規格等に関する法律 ; JAS法 ; Japanese Agricultural Standard ; JAS',
    value:
      '日本農林規格等に関する法律 ; JAS法 ; Japanese Agricultural Standard ; JAS',
    ja: '日本農林規格等に関する法律 ; JAS法',
  },
  {
    text: '計量法 ; - ; Measurement Act ; -',
    tag: '計量法 ; - ; Measurement Act ; -',
    value: '計量法 ; - ; Measurement Act ; -',
    ja: '計量法 ; -',
  },
  {
    text: '作業環境測定法 ; - ; Working Environment Measurement Act ; -',
    tag: '作業環境測定法 ; - ; Working Environment Measurement Act ; -',
    value: '作業環境測定法 ; - ; Working Environment Measurement Act ; -',
    ja: '作業環境測定法 ; -',
  },
  {
    text: '砕石法 ; - ; Crushed Stone Act ; -',
    tag: '砕石法 ; - ; Crushed Stone Act ; -',
    value: '砕石法 ; - ; Crushed Stone Act ; -',
    ja: '砕石法 ; -',
  },
  {
    text: '飼料の安全性の確保及び品質の改善に関する法律 ; 飼料安全法 ; Act on Safety Assurance and Quality Improvement of Feeds ; -',
    tag: '飼料の安全性の確保及び品質の改善に関する法律 ; 飼料安全法 ; Act on Safety Assurance and Quality Improvement of Feeds ; -',
    value:
      '飼料の安全性の確保及び品質の改善に関する法律 ; 飼料安全法 ; Act on Safety Assurance and Quality Improvement of Feeds ; -',
    ja: '飼料の安全性の確保及び品質の改善に関する法律 ; 飼料安全法',
  },
  {
    text: '肥料の品質の確保等に関する法律 ; - ; Fertilizer Control Act ; -',
    tag: '肥料の品質の確保等に関する法律 ; - ; Fertilizer Control Act ; -',
    value: '肥料の品質の確保等に関する法律 ; - ; Fertilizer Control Act ; -',
    ja: '肥料の品質の確保等に関する法律 ; -',
  },
  {
    text: '船員法 ; - ; Mariners Law ; -',
    tag: '船員法 ; - ; Mariners Law ; -',
    value: '船員法 ; - ; Mariners Law ; -',
    ja: '船員法 ; -',
  },
  {
    text: '医薬部外品原料規格 ; - ; Japanese Standards of Quasi-drug Ingredients ; JSQI',
    tag: '医薬部外品原料規格 ; - ; Japanese Standards of Quasi-drug Ingredients ; JSQI',
    value:
      '医薬部外品原料規格 ; - ; Japanese Standards of Quasi-drug Ingredients ; JSQI',
    ja: '医薬部外品原料規格 ; -',
  },
  {
    text: '化粧品原料基準 ; - ; The Japanese Standards of Cosmetic Ingredients ; JSCI',
    tag: '化粧品原料基準 ; - ; The Japanese Standards of Cosmetic Ingredients ; JSCI',
    value:
      '化粧品原料基準 ; - ; The Japanese Standards of Cosmetic Ingredients ; JSCI',
    ja: '化粧品原料基準 ; -',
  },
  /* {
    text: '有害物質規制法 ; - ; Toxic Substances Control Act ; TSCA',
    value: '有害物質規制法 ; - ; Toxic Substances Control Act ; TSCA',
    ja: '有害物質規制法 ; -',
    children: [
      { text: 'Section SNUR', value: 'Section SNUR' },
      { text: 'Section 5', value: 'Section 5' },
      { text: 'Section 6', value: 'Section 6' },
      { text: 'Section 12', value: 'Section 12' },
    ],
  },
  {
    text: '- ; - ; Proposition 65 ; Prop 65',
    value: '- ; - ; Proposition 65 ; Prop 65',
    ja: '- ; -',
  },
  {
    text: '- ; - ; SARA (Superfund Amendments and Reauthorization Act) ; -',
    value: '- ; - ; SARA (Superfund Amendments and Reauthorization Act) ; -',
    ja: '- ; -',
  },
  { text: '- ; - ; SARA 304 ; -', value: '- ; - ; SARA 304 ; -', ja: '- ; -' },
  {
    text: '- ; - ; SARA 302 Status ; -',
    value: '- ; - ; SARA 302 Status ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; SARA 311/312 Classification ; -',
    value: '- ; - ; SARA 311/312 Classification ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; SARA 313 Chemical ; -',
    value: '- ; - ; SARA 313 Chemical ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Clean Water Act ; CWA',
    value: '- ; - ; Clean Water Act ; CWA',
    ja: '- ; -',
  },
  {
    text: '大気清浄法 ; VOC規制 ; Clean Air Act ; VOC',
    value: '大気清浄法 ; VOC規制 ; Clean Air Act ; VOC',
    ja: '大気清浄法 ; VOC規制',
  },
  {
    text: '- ; - ; Occupational Safety and Health Administration ; OSHA',
    value: '- ; - ; Occupational Safety and Health Administration ; OSHA',
    ja: '- ; -',
  },
  {
    text: '- ; - ; U.S. State Right-to-Know Regulations ; EPCRA、SARA Title III',
    value:
      '- ; - ; U.S. State Right-to-Know Regulations ; EPCRA、SARA Title III',
    ja: '- ; -',
    children: [
      { text: '40 CFR 350', value: '40 CFR 350' },
      { text: '40 CFR 355', value: '40 CFR 355' },
      { text: '40 CFR 370', value: '40 CFR 370' },
      { text: '40 CFR 372', value: '40 CFR 372' },
    ],
  },
  {
    text: '- ; - ; U.S. Department of Transportation ; -',
    value: '- ; - ; U.S. Department of Transportation ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; U.S. Department of Homeland Security ; DHS',
    value: '- ; - ; U.S. Department of Homeland Security ; DHS',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Comprehensive Environmental Response, Compensation and Liability Act ; CERCLA',
    value:
      '- ; - ; Comprehensive Environmental Response, Compensation and Liability Act ; CERCLA',
    ja: '- ; -',
  },
  {
    text: '米国国家毒性プログラム ; - ; National Toxicology Program ; NTP',
    value: '米国国家毒性プログラム ; - ; National Toxicology Program ; NTP',
    ja: '米国国家毒性プログラム ; -',
  },
  {
    text: '国際がん研究機関 ; - ; International Agency for Research on Cancer ; IARC',
    value:
      '国際がん研究機関 ; - ; International Agency for Research on Cancer ; IARC',
    ja: '国際がん研究機関 ; -',
  },
  {
    text: '- ; - ; Workplace Hazardous Materials Information System ; WHMIS',
    value: '- ; - ; Workplace Hazardous Materials Information System ; WHMIS',
    ja: '- ; -',
  },
  {
    text: '- ; REACH規則 ; Regulation (EC) No 1907/2006 ; REACH',
    value: '- ; REACH規則 ; Regulation (EC) No 1907/2006 ; REACH',
    ja: '- ; REACH規則',
    children: [
      {
        text: 'SVHC (substances of very high concern)',
        value: 'SVHC (substances of very high concern)',
      },
      {
        text: 'REACH規則附属書XIV 認可対象物質リスト ; EU Authorisation List, ANNEX XIV',
        value:
          'REACH規則附属書XIV 認可対象物質リスト ; EU Authorisation List, ANNEX XIV',
      },
      {
        text: 'REACH規則附属書XVII 制限物質リスト ; EU Restriction list, ANNEX XVII',
        value:
          'REACH規則附属書XVII 制限物質リスト ; EU Restriction list, ANNEX XVII',
      },
    ],
  },
  {
    text: '- ; RoHS指令 ; 2011/65/EC ; RoHS',
    value: '- ; RoHS指令 ; 2011/65/EC ; RoHS',
    ja: '- ; RoHS指令',
  },
  {
    text: '- ; CLP、CLP規則 ; Regulation (EC) No 1272/2008 ; CLP',
    value: '- ; CLP、CLP規則 ; Regulation (EC) No 1272/2008 ; CLP',
    ja: '- ; CLP、CLP規則',
  },
  {
    text: 'ストックホルム条約 ; POPS ; Regulation (EC) No 1005/2009 ; POPS',
    value: 'ストックホルム条約 ; POPS ; Regulation (EC) No 1005/2009 ; POPS',
    ja: 'ストックホルム条約 ; POPS',
  },
  {
    text: '- ; - ; Regulation (EC) No 1223/2009 ; -',
    value: '- ; - ; Regulation (EC) No 1223/2009 ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Regulation (EU) 2019/1021 ; -',
    value: '- ; - ; Regulation (EU) 2019/1021 ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Regulation (EU) No 528/2012 ; -',
    value: '- ; - ; Regulation (EU) No 528/2012 ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Regulation (EU) No 649/2012 ; -',
    value: '- ; - ; Regulation (EU) No 649/2012 ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Regulation (EU) 2020/878 ; -',
    value: '- ; - ; Regulation (EU) 2020/878 ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Regulation EU 2015/830 ; -',
    value: '- ; - ; Regulation EU 2015/830 ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Regulation (EC) No 273/2004 ; -',
    value: '- ; - ; Regulation (EC) No 273/2004 ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Regulation (EC) No 111/2005 ; -',
    value: '- ; - ; Regulation (EC) No 111/2005 ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Regulation (EU) 2019/1148 ; -',
    value: '- ; - ; Regulation (EU) 2019/1148 ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; 67/548/EEC ; -',
    value: '- ; - ; 67/548/EEC ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; 1999/45/EC ; -',
    value: '- ; - ; 1999/45/EC ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; 2012/18/EU ; -',
    value: '- ; - ; 2012/18/EU ; -',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Regulation (EU) 453/2010 ; -',
    value: '- ; - ; Regulation (EU) 453/2010 ; -',
    ja: '- ; -',
  },
  {
    text: '国際貿易の対象となる特定の有害な化学物質及び駆除剤についての事前のかつ情報に基づく同意の手続に関するロッテルダム条約） ; PIC条約 ; Rotterdam Convention listed ingredients ; PIC',
    value:
      '国際貿易の対象となる特定の有害な化学物質及び駆除剤についての事前のかつ情報に基づく同意の手続に関するロッテルダム条約） ; PIC条約 ; Rotterdam Convention listed ingredients ; PIC',
    ja: '国際貿易の対象となる特定の有害な化学物質及び駆除剤についての事前のかつ情報に基づく同意の手続に関するロッテルダム条約） ; PIC条約',
  },
  {
    text: 'オゾン層を破壊する物質に関するモントリオール議定書 ; モントリオール議定書 ; Montreal Protocol on Substances that Deplete the Ozone Layer ; Montreal Protocol',
    value:
      'オゾン層を破壊する物質に関するモントリオール議定書 ; モントリオール議定書 ; Montreal Protocol on Substances that Deplete the Ozone Layer ; Montreal Protocol',
    ja: 'オゾン層を破壊する物質に関するモントリオール議定書 ; モントリオール議定書',
  },
  {
    text: '- ; - ; German Water Hazard Class  ; WGK',
    value: '- ; - ; German Water Hazard Class  ; WGK',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Lagerung von Gefahrstoffen: TRGS 510 aktualisiert, TRGS 509 neu ; TRGS 510',
    value:
      '- ; - ; Lagerung von Gefahrstoffen: TRGS 510 aktualisiert, TRGS 509 neu ; TRGS 510',
    ja: '- ; -',
  },
  {
    text: '危険化学品目録 ; - ; China Catalog of Hazardous chemicals 2015 ; -',
    value: '危険化学品目録 ; - ; China Catalog of Hazardous chemicals 2015 ; -',
    ja: '危険化学品目録 ; -',
  },
  {
    text: '安全衛生関係の内務省令 ; - ; Notification of the Ministry of Interior ; -',
    value:
      '安全衛生関係の内務省令 ; - ; Notification of the Ministry of Interior ; -',
    ja: '安全衛生関係の内務省令 ; -',
    children: [
      {
        text: 'Explosive Substances & Precursors (ministry of defence notification re: arms subject to imports license)',
        value:
          'Explosive Substances & Precursors (ministry of defence notification re: arms subject to imports license)',
      },
      {
        text: 'Notification of the Ministry of Interior Re:Work Safety Relating to Dangerous Chemicals',
        value:
          'Notification of the Ministry of Interior Re:Work Safety Relating to Dangerous Chemicals',
      },
      {
        text: 'Notification of the Ministry of Interior Re:Work Safety Relating to More Dangerous Chemicals',
        value:
          'Notification of the Ministry of Interior Re:Work Safety Relating to More Dangerous Chemicals',
      },
      {
        text: 'Reportable Hazardous Substances (Notification of Ministry of Industry Re:Bases respecting report of quantity of hazardous materials under Department of Industrial Works, B.E. 2547)',
        value:
          'Reportable Hazardous Substances (Notification of Ministry of Industry Re:Bases respecting report of quantity of hazardous materials under Department of Industrial Works, B.E. 2547)',
      },
      {
        text: '労働者の健康又は身体に潜在的な危険な作業を定める内務省令 ; Notification of the Ministry of Interior Re: Prescribing Won(s Potentially　Harmful to health or Person of Employees',
        value:
          '労働者の健康又は身体に潜在的な危険な作業を定める内務省令 ; Notification of the Ministry of Interior Re: Prescribing Won(s Potentially　Harmful to health or Person of Employees',
      },
      {
        text: '作業に関連して発生する疾病を定める内務省令 ; Notification of the Ministry of Interior Re: Diseases Arising in Connection with　Work',
        value:
          '作業に関連して発生する疾病を定める内務省令 ; Notification of the Ministry of Interior Re: Diseases Arising in Connection with　Work',
      },
      {
        text: '機械作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re:　Safety in Working with Machinery',
        value:
          '機械作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re:　Safety in Working with Machinery',
      },
      {
        text: '作業環境に係る作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Respect to Environmental Conditions',
        value:
          '作業環境に係る作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Respect to Environmental Conditions',
      },
      {
        text: '作業環境（化学品）に係る作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Respect to Environmental Conditions (Chemical)',
        value:
          '作業環境（化学品）に係る作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Respect to Environmental Conditions (Chemical)',
      },
      {
        text: '電気安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Connection with Electricity',
        value:
          '電気安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Connection with Electricity',
      },
      {
        text: '潜水作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Respect to Environmental Conditions (Diving)',
        value:
          '潜水作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Respect to Environmental Conditions (Diving)',
      },
      {
        text: '材料運搬用仮設リフトに係る建設作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Construction Work Relating to Temporary Lift for Carriage of Materials',
        value:
          '材料運搬用仮設リフトに係る建設作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Construction Work Relating to Temporary Lift for Carriage of Materials',
      },
      {
        text: '足場の建設作業に係る作業安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Construction Work Relating to Scaffoldings',
        value:
          '足場の建設作業に係る作業安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Construction Work Relating to Scaffoldings',
      },
      {
        text: "労働者の作業安全に関する内務省令 ; Notification of the Ministry of Interior Subject: Employees' Work Safety",
        value:
          "労働者の作業安全に関する内務省令 ; Notification of the Ministry of Interior Subject: Employees' Work Safety",
      },
      {
        text: '建設工事区域内作業安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Construction Work Governing Construction Areas',
        value:
          '建設工事区域内作業安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Construction Work Governing Construction Areas',
      },
      {
        text: '労働者の健康および衛生に係る福祉を定める内務省令 ; Notification of the Ministry of Interior Re:　Prescribing welfare in connection with the health and sanitation of employees',
        value:
          '労働者の健康および衛生に係る福祉を定める内務省令 ; Notification of the Ministry of Interior Re:　Prescribing welfare in connection with the health and sanitation of employees',
      },
      {
        text: 'クレーン及びデリック作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety when Working With Cranes or Derricks',
        value:
          'クレーン及びデリック作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety when Working With Cranes or Derricks',
      },
      {
        text: '基礎杭打作業の安全に関する内務省令 ; Notification of the Ministry Interior Re: Safety in Performing Work Connected with Piling',
        value:
          '基礎杭打作業の安全に関する内務省令 ; Notification of the Ministry Interior Re: Safety in Performing Work Connected with Piling',
      },
      {
        text: '換気の悪い場所における作業の安全に関する内務省令 ; Notification of the Ministry Interior Re: Working Safety in Confined Space',
        value:
          '換気の悪い場所における作業の安全に関する内務省令 ; Notification of the Ministry Interior Re: Working Safety in Confined Space',
      },
      {
        text: '危険化学品に係る作業の安全に関する内務省令 ; Notification of the Ministry Interior Re: Working Safety Relating to Harmful Chemicals',
        value:
          '危険化学品に係る作業の安全に関する内務省令 ; Notification of the Ministry Interior Re: Working Safety Relating to Harmful Chemicals',
      },
      {
        text: 'ボイラーに係る作業の安全に関する内務省令 ; Notification of the Ministry Interior Re: Working Safety Connected to Boilers',
        value:
          'ボイラーに係る作業の安全に関する内務省令 ; Notification of the Ministry Interior Re: Working Safety Connected to Boilers',
      },
      {
        text: '材料の飛来・落下、転落又は崩壊のおそれのある場所における作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Sites where Have the Danger of Falling from High Elevations, and Bounced Materials , Falls and Collapses',
        value:
          '材料の飛来・落下、転落又は崩壊のおそれのある場所における作業の安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety in Sites where Have the Danger of Falling from High Elevations, and Bounced Materials , Falls and Collapses',
      },
      {
        text: '労働者に対する火災からの防護と予防についての作業安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety Relating to Protection and Prevention of Fire for Empoyees',
        value:
          '労働者に対する火災からの防護と予防についての作業安全に関する内務省令 ; Notification of the Ministry of Interior Re: Working Safety Relating to Protection and Prevention of Fire for Empoyees',
      },
    ],
  },
  {
    text: '- ; - ; EINECS ; EINECS',
    value: '- ; - ; EINECS ; EINECS',
    ja: '- ; -',
  },
  {
    text: '- ; - ; ELINCS ; ELINCS',
    value: '- ; - ; ELINCS ; ELINCS',
    ja: '- ; -',
  },
  {
    text: '- ; - ; REACH ; REACH、92/32/EEC、NLP',
    value: '- ; - ; REACH ; REACH、92/32/EEC、NLP',
    ja: '- ; -',
  },
  {
    text: 'オーストラリア工業化学品インベントリ ; - ; Australian Inventory of Industrial Chemicals ; AIIC、AICS',
    value:
      'オーストラリア工業化学品インベントリ ; - ; Australian Inventory of Industrial Chemicals ; AIIC、AICS',
    ja: 'オーストラリア工業化学品インベントリ ; -',
  },
  {
    text: '中国現有化学物質名録 ; - ; China. Inventory of Existing Chemical Substances ; IECSC',
    value:
      '中国現有化学物質名録 ; - ; China. Inventory of Existing Chemical Substances ; IECSC',
    ja: '中国現有化学物質名録 ; -',
  },
  {
    text: '- ; - ; Taiwan Existing Chemical Substance Inventory ; TCSI、NECI、CSNN、NCSR',
    value:
      '- ; - ; Taiwan Existing Chemical Substance Inventory ; TCSI、NECI、CSNN、NCSR',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Canada. Domestic Substances List ; DSL',
    value: '- ; - ; Canada. Domestic Substances List ; DSL',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Canada. Non-Domestic Substance Listing ; NDSL',
    value: '- ; - ; Canada. Non-Domestic Substance Listing ; NDSL',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Philippines. Inventory of Chemicals / Chemical Substances ; PICCS',
    value:
      '- ; - ; Philippines. Inventory of Chemicals / Chemical Substances ; PICCS',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Korea. Existing Chemicals Inventory ; KECI、KECL、ECL、K-REACH',
    value:
      '- ; - ; Korea. Existing Chemicals Inventory ; KECI、KECL、ECL、K-REACH',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Mexico. National Inventory of Chemical Substances ; INSQ',
    value: '- ; - ; Mexico. National Inventory of Chemical Substances ; INSQ',
    ja: '- ; -',
  },
  {
    text: '- ; - ; New Zealand. Inventory of Chemicals ; NZIoC、HSNO',
    value: '- ; - ; New Zealand. Inventory of Chemicals ; NZIoC、HSNO',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Switzerland. Inventory of Notified New Substances ; ChemO、Swiss',
    value:
      '- ; - ; Switzerland. Inventory of Notified New Substances ; ChemO、Swiss',
    ja: '- ; -',
  },
  {
    text: '- ; - ; Thailand Existing Chemicals Inventory ; TECI',
    value: '- ; - ; Thailand Existing Chemicals Inventory ; TECI',
    ja: '- ; -',
  },
  {
    text: '国家化学品インベントリ ; - ; Vietnam National Chemical Inventory ; NCI',
    value:
      '国家化学品インベントリ ; - ; Vietnam National Chemical Inventory ; NCI',
    ja: '国家化学品インベントリ ; -',
  }, */
];
