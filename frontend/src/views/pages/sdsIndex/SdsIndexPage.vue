<template>
  <div>
    <v-main class="d-flex flex-row fill-height pt-0">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row align-start">
          <SdsSearchForm
            :keyword-list.sync="keywordList"
            :disabled="isLoading"
            @change="handleChangeKeywords"
          />

          <v-btn
            class="ml-5 custom-form-item primary--text"
            outlined
            :disabled="isLoading"
            @change="handleChangeKeywords"
          >
            {{ $t(sharedMessages.search) }}
          </v-btn>

          <v-btn
            outlined
            class="ml-5 custom-form-item primary--text"
            :disabled="isLoading"
            @click="toggleSdsFilter"
          >
            <v-icon left>mdi-filter</v-icon>
            {{ $t(sharedMessages.filter) }}
          </v-btn>

          <v-spacer></v-spacer>
          <ExportSdses
            :operations="exportOperations"
            :selected-sdses="selectedSdses"
            :keyword-list="keywordList"
            :current-filter-params="currentFilterParams"
            :is-selected-whole-sdses="isSelectedWholeSdses"
            :total="total"
            @successSubmitExportAction="handleExportSubmit"
          />
        </div>

        <SdsCurrentFilter
          v-if="hasFilterParams"
          :upload-users="uploadUsers"
          :status="statusOptions"
          :tags="tags"
          :departments="companyDepartments"
          :dynamic-lists="dynamicLists"
          :current-filter-params="currentFilterParams"
          :reset-filters="resetFilters"
          @update="removeFilterParams"
        />

        <SdsFilterForm
          :is-open="isSdsFilterOpen"
          :form-filter-params="formFilterParams"
          :status-options="statusOptions"
          :user-options="userOptions"
          :tag-options="tagOptions"
          :department-options="departmentOptions"
          :dynamic-list-options="dynamicListOptions"
          :on-apply-filter="applyFilterParams"
          :on-close="toggleSdsFilter"
          @update="updateFormFilterParam"
        />

        <p style="font-size: 14px">{{ $t(m.totalCount, { total }) }}</p>

        <CompanySdsTable
          class="fill-height mt-2"
          :sort-state="sortState"
          :toggle-sort="toggleSort"
          :toggle-selected-sds="toggleSelectedSds"
          :toggle-all-selected-sdses="toggleAllSelectedSdses"
          :toggle-whole-selected-sdses="toggleWholeSelectedSdses"
          :on-click-product-name="handleClickProductName"
          :on-click-product-code="handleClickProductCode"
          :on-click-department="handleClickDepartment"
          :on-click-manufacturer-name="handleClickManufacturerName"
          :on-click-tag="handleClickTag"
          :on-click-status="handleClickStatus"
          :items-per-page.sync="limit"
          :page.sync="page"
          :total="total"
          :safety-data-sheets.sync="sdses"
          :is-change="isChange"
          :is-loading="isLoading"
          :active-sds="activeSds"
          :selected-sdses="selectedSdses"
          :is-selected-all-sdses="isSelectedAllSdses"
          :is-selected-indeterminate-sdses="isSelectedIndeterminateSdses"
          :is-selected-whole-sdses="isSelectedWholeSdses"
          @showSdsDetail="showSdsDetail"
          @fetchItems="fetchSdses"
          @exportCreateSimple="exportCreateSimple"
          @exportCreateSimpleV3="exportCreateSimpleV3"
        />
      </div>

      <SdsBottomSheet
        :total="total"
        :is-editable="true"
        :is-loading-update="isLoading"
        :is-loading-delete="isLoading"
        :selected-sdses="selectedSdses"
        :is-downloadable="isDownloadable"
        :upload-progress="uploadProgress"
        :reset-selected-sdses="resetSelectedSdses"
        :is-selected-all-sdses="isSelectedAllSdses"
        :is-selected-whole-sdses="isSelectedWholeSdses"
        :toggle-whole-selected-sdses="toggleWholeSelectedSdses"
        :is-disable-sds-bulk-csv-dialog="isDisableSdsBulkCsvDialog"
        :is-visible-csv-validation-dialog="isVisibleCSVValidationDialog"
        :is-pass-validation="isPassValidation"
        @delete="doDeleteCompanySdses"
        @update="updateSelectedSdses"
        @downloadCSV="doDownloadSelectedSdsesCSV"
        @uploadCSV="handleFileUpload"
        @upDateUploadProgress="handleUploadProgressUpdate"
        @updateisVisibleCSVValidationDialog="updateisVisibleCSVValidationDialog"
        @updateIsPassValidation="updateIsPassValidation"
      />

      <CsvValidationDialog
        v-model="isVisibleCSVValidationDialog"
        :total-changed-number="totalChangedNumber"
        :name-changed-number="nameChangedNumber"
        :risk-assess-date-changed-number="riskAssessDateChangedNumber"
        :supplier-confirmation-date-changed-number="
          supplierConfirmationDateChangedNumber
        "
        :department-changed-number="departmentChangedNumber"
        :tag-changed-number="tagChangedNumber"
        :product-code-changed-number="productCodeChangedNumber"
        @uploadCSV="doUploadSelectedSdsesCSV"
      />

      <CsvBulkUpdateProcessingDialog
        v-model="isVisibleCsvBulkUpdateProcessingDialog"
      />
    </v-main>
    <SdsTableDrawer
      v-if="showSdsDetailView"
      :is-editing.sync="isEditing"
      :is-loading-sds="isLoading"
      :status-list="statusList"
      :status-options="statusOptions"
      :show-sds-detail-view.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :uuid="activeSds.uuid"
      :status-id.sync="activeSds.status_id"
      :published-at.sync="activeSds.published_at"
      :revised-at.sync="activeSds.revised_at"
      :created-at="activeSds.created_at"
      :updated-at="activeSds.updated_at"
      :upload-user="activeSds.created_user"
      :name.sync="activeSds.name"
      :products.sync="activeSds.sds_products"
      :product-codes.sync="activeSds.product_codes"
      :note.sync="activeSds.note"
      :admin-note="activeSds.admin_note"
      :sds-section8-list.sync="activeSds.sds_section8_list"
      :un-number.sync="activeSds.sds_section14.un_number"
      :supplier-confirmed-at.sync="activeSds.supplier_confirmed_at"
      :assessed-at.sync="activeSds.assessed_at"
      :has-prev-sds="!isLoading && hasPrevSds"
      :has-next-sds="!isLoading && hasNextSds"
      :product-form-items.sync="productFormItems"
      :material-form-items.sync="materialFormItems"
      :cas-form-items.sync="casFormItems"
      :can-export-create-simple-count.sync="canExportCreateSimpleCount"
      :can-export-create-simple-count-v3.sync="canExportCreateSimpleCountV3"
      :dynamic-lists="dynamicLists"
      :dynamic-list-result="activeSds.dynamic_list_result"
      :assistant-log-cross-checks="activeSds.assistant_log_cross_checks"
      :file-tags="activeSds.tags"
      :attachments.sync="activeSds.attachments"
      :departments.sync="activeSds.departments"
      :company-departments="companyDepartments"
      :active-sds.sync="activeSds"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanySds="
        (newTags, newDepartments) =>
          doUpdateCompanySds(activeSds.uuid, activeSds, newTags, newDepartments)
      "
      @cancelEdit="cancelEdit(activeSds.uuid)"
      @exportCreateSimple="exportCreateSimple(activeSds.uuid)"
      @exportCreateSimpleV3="exportCreateSimpleV3(activeSds.uuid)"
      @editDynamicListResult="editDynamicListResult"
      @addDynamicListResult="addDynamicListResult"
      @deleteDynamicListResult="deleteDynamicListResult"
    />
    <DownloadProgress
      :dialog-show="dialogShow"
      @cancelExportCreateSimple="cancelExportCreateSimple"
    />
  </div>
</template>

<script lang="ts">
import { readCompanyId } from '@/store/main/getters';
import { commitAddNotification } from '@/store/main/mutations';
import { computed, defineComponent, onMounted, ref, watch } from 'vue';
import { NavigationGuardNext, Route } from 'vue-router';
import { DynamicList } from '@/interfaces/api/general/dynamicList';
import { FormItem } from '@/interfaces/lib/model';
import { Sds, SdsDynamicListResult } from '@/interfaces/model/general/sds';
import { Department } from '@/interfaces/model/general/department';
import { MAX_LIMIT } from '@/lib/constant';
import { getPdfDisplayOptions, getStatusList } from '@/lib/formItem';
import { removeLastPdfExtension } from '@/lib/formatter';
import { casNumberPattern } from '@/lib/regex';
import router from '@/router';
import { store } from '@/store/index';
import {
  dispatchCancelCreateSimpleExportRequest,
  dispatchDeleteDynamicListResult,
  dispatchGetDynamicLists,
  dispatchGetExportCreateSimple,
  dispatchGetExportCreateSimpleV3,
  dispatchPostDynamicListResult,
  dispatchPutDynamicListResult,
  dispatchUpdateCompanySdses,
  dispatchGetCompanyUploadUsers,
} from '@/store/main/actionsMain';
import SdsBottomSheet from '@/views/dashboard/bottomSheet/SdsBottomSheet.vue';
import CsvValidationDialog from '@/views/dashboard/bottomSheet/CsvValidationDialog.vue';
import CsvBulkUpdateProcessingDialog from '@/views/dashboard/bottomSheet/CsvBulkUpdateProcessingDialog.vue';
import CompanySdsTable from '@/views/dashboard/CompanySdsTable.vue';
import DownloadProgress from '@/views/dashboard/DownloadProgress.vue';
import SdsSearchForm from '@/views/dashboard/SdsSearchForm.vue';
import SdsFilterForm from '@/views/pages/sdsIndex/SdsFilterForm.vue';
import SdsCurrentFilter from '@/views/pages/sdsIndex/SdsCurrentFilter.vue';
import SdsTableDrawer from '@/views/dashboard/sdsDrawer/SdsTableDrawer.vue';
import {
  useSdsComposable,
  SortState,
  ActualUseSdsComposable,
} from '@/composables/useSds';
import ExportSdses from '@/views/pages/sdsIndex/ExportSdses.vue';
import { Tag, TagResponse } from '@/interfaces/model/general/tag';
import { UpdateCompanySdsesRequestBody } from '@/interfaces/api/general/company';
import { useSelectedItemsComposable } from '@/composables/useSelectedItems';
import { useDepartmentComposable } from '@/composables/useDepartment';
import { usePermissionComposable } from '@/composables/usePermission';
import { useTagComposable } from '@/composables/useTag';
import { NewSds } from '@/lib/constructor/model/general/sds';
import { useDownloadExportSdses } from '@/composables/useDownloadExportSdses';
import { useSdsesExport } from '@/composables/useSdsesExport';
import {
  convertFilterParamsToRequest,
  SdsesFilterParamsKeys,
  SdsesFilterParamsValue,
  useSdsFilter,
} from '@/composables/useSdsFilter';
import { User } from '@/interfaces/vuex/user';
import { defineMessages } from '@/lib/i18n';
import Papa, { ParseResult } from 'papaparse';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import { readUserLocale } from '@/store/main/getters';
import Encoding from 'encoding-japanese';
import chardet from 'chardet';
import iconv from 'iconv-lite';
import { ProductCode } from '@/interfaces/model/general/product_code';
import VueI18n from 'vue-i18n';

const locale = computed(() => readUserLocale(store));

const $t = i18n.t.bind(i18n);
const pdfDisplayOptions = getPdfDisplayOptions();
const statusList = getStatusList();

const m = defineMessages({
  updateSuccess: '選択したSDSを更新しました。',
  totalCount: '全 {total}件',
  csvDateLimit: '5000以上のデータをアップロードできません。',
  encodeTypeInvalid: 'フィールド内の文字エンコードが無効です。',
  sdsIdIsNotNull: 'SDS IDは空にできません。',
  sdsIdIsNotExist: 'SDS IDに該当するSDSが存在しません。',
  sdsNameIsNotNull: 'SDS名は空にできません。',
  sdsFileIsNotPdf: 'ファイルがpdfではありません。',
  sdsDepartmentCharatorIssue:
    '部署名には日本語、アルファベット、数字などを使用してください（文頭には特殊文字は使用できません）。',
  sdsDepartmentNonExist: '部署名が無効です。',
  sdsDepartmentNonEdit: '自分が所属していない部署のSDSは編集できません。',
  sdsTagNameIsNotOver45: 'タグ名は45文字以内で入力してください。',
  sdsTagNameInvalid: 'タグ名が無効です。',
  sdsRiskAssessDateType:
    'リスクアセスメント実施日は YYYY-MM-DD 形式である必要があります。',
  sdsSupplierConfirmationDateType:
    'サプライヤーへの確認日は YYYY-MM-DD 形式である必要があります。',
});

interface ValidationResult {
  isError: boolean;
  errorMessages: string;
}

interface csvItem {
  ファイルの固有ID: string;
  PDFのファイル名: string;
  リスクアセスメント実施日: string;
  サプライヤーへの確認日: string;
  担当部署: string;
  タグ: string;
  製品コード: string;
}

export default defineComponent({
  components: {
    SdsBottomSheet,
    CsvValidationDialog,
    CsvBulkUpdateProcessingDialog,
    CompanySdsTable,
    SdsTableDrawer,
    SdsSearchForm,
    SdsFilterForm,
    SdsCurrentFilter,
    DownloadProgress,
    ExportSdses,
  },
  beforeRouteLeave(to: Route, from: Route, next: NavigationGuardNext): void {
    if (this.isEditing) {
      const isAllowed: boolean = window.confirm(
        $t(sharedMessages?.confirmLeave)
      );
      if (isAllowed) {
        next();
      }
    } else {
      next();
    }
  },
  setup() {
    const showSdsDetailView = ref<boolean>(false);
    const pdfName = ref<string>('');
    const keywordList = ref<Array<string>>([]);
    const productFormItems = ref<Array<{ text: string; value: number }>>([]);
    const materialFormItems = ref<Array<FormItem>>([]);
    const casFormItems = ref<Array<FormItem>>([]);
    const page = ref<number>(1);
    const limit = ref<number>(50);
    const isEditing = ref<boolean>(false);
    const isLoading = ref<boolean>(false);
    const isDownloadable = ref<boolean>(false);
    const canExportCreateSimpleCount = ref<number>(0);
    const canExportCreateSimpleCountV3 = ref<number>(0);
    const dialogShow = ref<boolean>(false);

    const isChange = ref<number>(0);
    const isSdsFilterOpen = ref(false);
    const dynamicLists = ref<Array<DynamicList>>([]);
    const uploadUsers = ref<User[]>([]);
    const activeSds = ref<Sds>(NewSds);
    const currentIndex = ref(0);

    const parsedCSVData = ref<Array<csvItem>>([]);
    const isVisibleCSVValidationDialog = ref<boolean>(false);
    const isVisibleCsvBulkUpdateProcessingDialog = ref<boolean>(false);
    const totalChangedNumber = ref<number>(0);
    const nameChangedNumber = ref<number>(0);
    const riskAssessDateChangedNumber = ref<number>(0);
    const supplierConfirmationDateChangedNumber = ref<number>(0);
    const departmentChangedNumber = ref<number>(0);
    const tagChangedNumber = ref<number>(0);
    const productCodeChangedNumber = ref<number>(0);

    const isDisableSdsBulkCsvDialog = ref<boolean>(true);
    const uploadProgress = ref<number>(0);
    const isPassValidation = ref<boolean>(false);
    const changedCsvData = ref<Array<csvItem>>([]);

    const {
      sds,
      sdses,
      total,
      pdfBlob,
      wholeSds,
      companyUploadUsers,
      fetchCompanySds,
      fetchCompanySdses,
      fetchSdsPdf,
      fetchCompanySdsesCount,
      fetchCompanySdsesCountWithCondition,
      updateCompanySds,
      deleteCompanySdses,
      downloadSelectedSdsesCSV,
      uploadSelectedSdsesCSV,
    } = useSdsComposable();
    const { getCompanyDepartments, companyDepartments } =
      useDepartmentComposable();
    const { tags, getCompanyTag } = useTagComposable();
    const [
      selectedSdses,
      isSelectedAllSdses,
      isSelectedIndeterminateSdses,
      isSelectedWholeSdses,
      toggleSelectedSds,
      toggleAllSelectedSdses,
      toggleWholeSelectedSdses,
      resetSelectedSdses,
    ] = useSelectedItemsComposable<Sds>(
      sdses.value,
      (sds1, sds2) => sds1.uuid === sds2.uuid
    );
    const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
    const {
      currentFilterParams,
      updateFormFilterParam,
      applyFormFilterParams,
      formFilterParams,
      statusOptions,
      userOptions,
      departmentOptions,
      dynamicListOptions,
      tagOptions,
      hasFilterParams,
    } = useSdsFilter(uploadUsers, tags, companyDepartments, dynamicLists);

    const { downloadExportSdses } = useDownloadExportSdses();
    const { exportOperations, fetchCompanyExportOperations } = useSdsesExport();

    const sortState = ref<SortState>({
      name: 'none',
      revised_at: 'none',
      created_at: 'none',
      assessed_at: 'none',
      supplier_confirmed_at: 'none',
    });

    const handleClickProductName = (name: string): void => {
      updateFormFilterParam('productName', name);

      applyFilterParams();
    };

    const handleClickManufacturerName = (name: string): void => {
      updateFormFilterParam('manufacturerName', name);

      applyFilterParams();
    };

    const handleClickProductCode = (code: string): void => {
      updateFormFilterParam('productCode', code);

      applyFilterParams();
    };

    const handleClickTag = (tag: TagResponse): void => {
      const newParams = Array.from(
        new Set([...formFilterParams.value.tagIds, tag.id])
      );
      updateFormFilterParam('tagIds', newParams);

      applyFilterParams();
    };

    const handleClickDepartment = (department: Department): void => {
      const newParams = Array.from(
        new Set([...formFilterParams.value.departmentUuids, department.uuid])
      );
      updateFormFilterParam('departmentUuids', newParams);

      applyFilterParams();
    };

    const handleClickStatus = (statusGroupId: string): void => {
      const newParams = Array.from(
        new Set([...formFilterParams.value.statusGroupId, statusGroupId])
      );
      updateFormFilterParam('statusGroupId', newParams);

      applyFilterParams();
    };

    const removeFilterParams = (
      key: SdsesFilterParamsKeys,
      value: SdsesFilterParamsValue
    ) => {
      updateFormFilterParam(key, value);

      applyFilterParams();
    };

    const handleExportSubmit = () => {
      selectedSdses.value = [];
    };

    const toggleSort = (column: string): void => {
      if (sortState.value[column] === 'none') {
        sortState.value[column] = 'asc';
      } else if (sortState.value[column] === 'asc') {
        sortState.value[column] = 'desc';
      } else {
        sortState.value[column] = 'none';
      }
      Object.keys(sortState.value).forEach((key) => {
        if (key !== column) {
          sortState.value[key] = 'none';
        }
      });
      applyFilterParams();
    };

    const cancelExportCreateSimple = (): void => {
      dispatchCancelCreateSimpleExportRequest(store);
      dialogShow.value = false;
    };

    watch(showSdsDetailView, (next) => {
      if (next === false) {
        activeSds.value = NewSds;
      }
    });

    const hasPrevSds = computed((): boolean => {
      return currentIndex.value > 0;
    });

    const hasNextSds = computed((): boolean => {
      return currentIndex.value < sdses.value.length - 1;
    });

    const showPrevSds = (): void => {
      const index = currentIndex.value - 1;

      showSdsDetail(sdses.value[index], index);
    };

    const showNextSds = async (): Promise<void> => {
      const index = currentIndex.value + 1;

      showSdsDetail(sdses.value[index], index);
    };

    const resetPagenation = (): void => {
      page.value = 1;
    };

    const showSdsDetail = async (item: Sds, index: number): Promise<void> => {
      await doFetchCompanySds(item.uuid);
      await doFetchPdf(item.uuid);

      showSdsDetailView.value = true;
      activeSds.value = { ...sds.value };
      isLoading.value = true;

      canExportCreateSimpleCount.value = 0;
      canExportCreateSimpleCountV3.value = 0;

      currentIndex.value = index;

      productFormItems.value.splice(0);
      productFormItems.value.push(
        ...item.sds_products.map((x, idx) => {
          return {
            text: x.name,
            value: idx,
          };
        })
      );
      materialFormItems.value.splice(0);
      casFormItems.value.splice(0);
      for (const product of sds.value.sds_products) {
        // material_list内のcas_listをcasNumberPatternでマッチングし、1つ以上マッチしたらcanExportCreateSimpleCountV3をインクリメント
        const casList = product.sds_section3.material_list
          .map((x) => x.cas_list)
          .flat()
          .filter((x) => x.cas_number.match(casNumberPattern));
        if (casList.length > 0) {
          canExportCreateSimpleCountV3.value++;
        }

        for (const material of product.sds_section3.material_list) {
          materialFormItems.value.push({
            text: material.material_name,
            value: material.material_name,
          });
          for (const cas of material.cas_list) {
            casFormItems.value.push({
              text: cas.cas_number,
              value: cas.cas_number,
            });
            if (cas.cas_number.match(casNumberPattern)) {
              canExportCreateSimpleCount.value++;
            }
          }
        }
      }

      isLoading.value = false;
    };

    const doFetchPdf = async (sdsId: string): Promise<void> => {
      fetchSdsPdf({
        companyId: readCompanyId(store),
        sdsId: sdsId,
      });
    };

    const doFetchCompanySds = async (sdsId: string): Promise<void> => {
      await fetchCompanySds({
        sdsId: sdsId,
      });
    };

    const doDeleteCompanySdses = async (): Promise<void> => {
      isLoading.value = true;
      try {
        await deleteCompanySdses({
          companyId: readCompanyId(store),
          data: {
            ...convertFilterParamsToRequest(currentFilterParams.value),
            sds_uuid_list: isSelectedWholeSdses.value
              ? []
              : selectedSdses.value.map((sds) => sds.uuid),
            is_selected_whole_sdses: isSelectedWholeSdses.value,
            keyword_list: keywordList.value,
          },
        });

        resetStatuses();
        await fetchSdses();
      } catch (error) {
        console.log(error);
      } finally {
        isLoading.value = false;
      }
    };

    const doUpdateCompanySds = async (
      sdsId: string,
      data: Sds,
      tags: TagResponse[],
      departments: Department[]
    ): Promise<void> => {
      await updateCompanySds(
        readCompanyId(store),
        sdsId,
        data,
        departments,
        tags,
        store.state.main.userProfile
      );
      await doFetchCompanySds(data.uuid);
      await fetchSdses();
    };

    const fetchDynamicLists = async () => {
      dynamicLists.value.splice(0);

      const res = await dispatchGetDynamicLists(store, {
        page: page.value - 1,
        limit: MAX_LIMIT,
        showAll: false,
      });
      if (res && res.data) {
        dynamicLists.value = [...res.data.items];
      }
    };

    const fetchUploadUsers = async () => {
      const res = await dispatchGetCompanyUploadUsers(store, {
        companyId: readCompanyId(store),
      });

      uploadUsers.value = [...res.data];
    };

    const cancelEdit = async (sdsId: string): Promise<void> => {
      isLoading.value = true;
      isChange.value++;
      try {
        await doFetchCompanySds(sdsId);

        productFormItems.value.splice(0);
        productFormItems.value.push(
          ...sds.value.sds_products.map((x, idx) => {
            return {
              text: x.name,
              value: idx,
            };
          })
        );
        materialFormItems.value.splice(0);
        casFormItems.value.splice(0);
        for (const product of sds.value.sds_products) {
          for (const material of product.sds_section3.material_list) {
            materialFormItems.value.push({
              text: material.material_name,
              value: material.material_name,
            });
            for (const cas of material.cas_list) {
              casFormItems.value.push({
                text: cas.cas_number,
                value: cas.cas_number,
              });
            }
          }
        }

        // activeSds を直接編集しているため、キャンセル時には元の値に戻す
        activeSds.value = { ...sds.value };
      } finally {
        isChange.value++;
        isLoading.value = false;
      }
    };

    const confirmSave = (event: {
      preventDefault: () => void;
      returnValue: VueI18n.TranslateResult;
    }): void => {
      if (isEditing.value) {
        event.preventDefault();
        event.returnValue = $t(sharedMessages.confirmLeave);
      }
    };

    const exportCreateSimple = async (sdsId: string): Promise<void> => {
      try {
        dialogShow.value = true;

        const res = await dispatchGetExportCreateSimple(store, {
          sdsId: sdsId,
        });
        if (res) {
          const blob = new Blob([res.data], {
            type: 'application/zip',
          });
          const exportSds = sdses.value.find((x) => x.uuid === sdsId);
          //for type guard
          if (!exportSds) {
            return;
          }
          const link = document.createElement('a');

          const fileName = removeLastPdfExtension(exportSds.name);
          const now = new Date();

          // 日本のタイムゾーンに変換
          const japanTime = new Intl.DateTimeFormat(locale.value, {
            timeZone: 'Asia/Tokyo',
            year: 'numeric',
            month: '2-digit',
            day: '2-digit',
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit',
          }).format(now);

          // YYYY-MM-DD HH:mm:ss 形式に整形
          const timestampString = japanTime
            .replace(/\//g, '-')
            .replace(/\s/, ' ')
            .replace(/:/g, '');

          link.href = URL.createObjectURL(blob);
          link.download = `${fileName}_${timestampString}_CREATE SIMPLE v2.5.1.zip`;
          link.click();
          URL.revokeObjectURL(link.href);
        }
      } catch (error) {
        console.log(error);
      } finally {
        dialogShow.value = false;
      }
    };

    const exportCreateSimpleV3 = async (sdsId: string): Promise<void> => {
      try {
        dialogShow.value = true;

        const res = await dispatchGetExportCreateSimpleV3(store, {
          sdsId: sdsId,
        });
        if (res) {
          const blob = new Blob([res.data], {
            type: 'application/zip',
          });
          const exportSds = sdses.value.find((x) => x.uuid === sdsId);
          //for type guard
          if (!exportSds) {
            return;
          }

          const link = document.createElement('a');

          const fileName = removeLastPdfExtension(exportSds.name);
          const now = new Date();

          // 日本のタイムゾーンに変換
          const japanTime = new Intl.DateTimeFormat(locale.value, {
            timeZone: 'Asia/Tokyo',
            year: 'numeric',
            month: '2-digit',
            day: '2-digit',
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit',
          }).format(now);

          // YYYY-MM-DD HH:mm:ss 形式に整形
          const timestampString = japanTime
            .replace(/\//g, '-')
            .replace(/\s/, ' ')
            .replace(/:/g, '');

          link.href = URL.createObjectURL(blob);
          link.download = `${fileName}_${timestampString}_CREATE SIMPLE v3.0.4.zip`;
          link.click();
          URL.revokeObjectURL(link.href);
        }
      } catch (error) {
        console.log(error);
      } finally {
        dialogShow.value = false;
      }
    };

    const editDynamicListResult = async (
      sdsId: string,
      dynamicListId: number,
      dynamicListResult: SdsDynamicListResult
    ): Promise<void> => {
      try {
        const res = await dispatchPutDynamicListResult(store, {
          sdsId: sdsId,
          dynamicListId: dynamicListId,
          dynamicListResult: dynamicListResult,
        });

        if (res) {
          await doFetchCompanySds(sdsId);
        }
      } catch (error) {
        console.log(error);
      }
    };

    const addDynamicListResult = async (
      sdsId: string,
      dynamicListId: number
    ): Promise<void> => {
      try {
        const res = await dispatchPostDynamicListResult(store, {
          sdsId: sdsId,
          dynamicListId: dynamicListId,
        });
        if (res) {
          await doFetchCompanySds(sdsId);
        }
      } catch (error) {
        console.log(error);
      }
    };

    const deleteDynamicListResult = async (
      sdsId: string,
      dynamicListId: number
    ): Promise<void> => {
      try {
        const res = await dispatchDeleteDynamicListResult(store, {
          sdsId: sdsId,
          dynamicListId: dynamicListId,
        });
        if (res) {
          await doFetchCompanySds(sdsId);
        }
      } catch (error) {
        console.log(error);
      }
    };

    const toggleSdsFilter = (): void => {
      isSdsFilterOpen.value = !isSdsFilterOpen.value;
    };

    const updateSelectedSdses = async (
      form: Omit<UpdateCompanySdsesRequestBody, 'sds_uuid_list'>
    ) => {
      isLoading.value = true;
      try {
        const res = await dispatchUpdateCompanySdses(store, {
          companyId: readCompanyId(store),
          data: {
            ...form,
            ...convertFilterParamsToRequest(currentFilterParams.value),
            sds_uuid_list: isSelectedWholeSdses.value
              ? []
              : selectedSdses.value.map((sds) => sds.uuid),
            is_selected_whole_sdses: isSelectedWholeSdses.value,
            keyword_list: keywordList.value,
          },
        });
        if (res && res.data) {
          commitAddNotification(store, {
            messageKey: `${$t(m.updateSuccess)}`,
            color: 'success',
          });
        }
        await fetchSdses();
        selectedSdses.value = [];
      } catch (error) {
        console.log(error);
      } finally {
        isLoading.value = false;
      }
    };
    const doDownloadSelectedSdsesCSV = async (): Promise<void> => {
      isLoading.value = true;
      isDownloadable.value = true;
      try {
        const response = await downloadSelectedSdsesCSV({
          companyId: store.state.main.company.uuid,
          data: {
            ...convertFilterParamsToRequest(currentFilterParams.value),
            sds_uuid_list: isSelectedWholeSdses.value
              ? []
              : selectedSdses.value.map((sds) => sds.uuid),
            is_selected_whole_sdses: isSelectedWholeSdses.value,
            keyword_list: keywordList.value,
            limit: limit,
            page: page,
          },
        });
        const unicodeArray = Encoding.stringToCode(response);
        const sjisArray = Encoding.convert(unicodeArray, 'SJIS', 'UNICODE');
        const blob = new Blob([new Uint8Array(sjisArray)], {
          type: 'text/csv;charset=shift-jis;',
        });

        const link = document.createElement('a');
        link.href = URL.createObjectURL(blob);
        link.download = 'sds-data.csv';
        link.click();
        URL.revokeObjectURL(link.href);
      } catch (error) {
        commitAddNotification(store, {
          messageKey: `${error?.response?.data?.detail}`,
          color: 'error',
        });
      } finally {
        isLoading.value = false;
        isDownloadable.value = false;
      }
    };

    const chunkArray = (array: csvItem[], chunkSize: number) => {
      const result = [];
      for (let i = 0; i < array.length; i += chunkSize) {
        result.push(array.slice(i, i + chunkSize));
      }
      return result;
    };
    const doUploadSelectedSdsesCSV = async (
      isApproved: boolean,
      hideParentModal: boolean
    ): Promise<void> => {
      isLoading.value = true;
      isDisableSdsBulkCsvDialog.value = hideParentModal;
      let response = null;
      try {
        if (changedCsvData.value.length > 500) {
          const chunkedSdsList = chunkArray(changedCsvData.value, 500);
          for (let chunk of chunkedSdsList) {
            response = await uploadSelectedSdsesCSV({
              companyId: store.state.main.company.uuid,
              data: {
                ...convertFilterParamsToRequest(currentFilterParams.value),
                sds_uuid_list: chunk.map((sds) => sds.ファイルの固有ID),
                is_selected_whole_sdses: false,
                keyword_list: keywordList.value,
                sds_data: JSON.stringify(chunk),
                limit: chunk.length,
                page: page.value - 1,
                isApproved,
              },
            });
          }
        } else {
          response = await uploadSelectedSdsesCSV({
            companyId: store.state.main.company.uuid,
            data: {
              ...convertFilterParamsToRequest(currentFilterParams.value),
              sds_uuid_list: changedCsvData.value.map(
                (sds) => sds.ファイルの固有ID
              ),
              is_selected_whole_sdses: false,
              keyword_list: keywordList.value,
              sds_data: JSON.stringify(changedCsvData.value),
              limit: isSelectedWholeSdses.value
                ? limit.value
                : selectedSdses.value.length,
              page: page.value - 1,
              isApproved,
            },
          });
        }
        if (response) {
          commitAddNotification(store, {
            messageKey: '選択したSDSを更新しました。',
            color: 'success',
          });
          selectedSdses.value = [];
          await fetchSdses();
          isVisibleCsvBulkUpdateProcessingDialog.value = true;
        }
      } catch (error) {
        isLoading.value = false;
        commitAddNotification(store, {
          messageKey: 'SDS の更新に失敗しました。',
          color: 'error ',
        });
      } finally {
        isLoading.value = false;
      }
    };

    const handleUploadProgressUpdate = () => {
      uploadProgress.value = 0;
    };

    const updateisVisibleCSVValidationDialog = () => {
      isVisibleCSVValidationDialog.value = true;
    };

    const updateIsPassValidation = () => {
      isPassValidation.value = false;
    };

    const handleFileUpload = async (
      file: File,
      hideParentModal: boolean
    ): Promise<void> => {
      isLoading.value = true;
      const parsedData = await parseCSV(file);
      const isValidateMsg = await csvFileValidate(parsedData);
      if (isValidateMsg.isError) {
        isPassValidation.value = false;
        const errorMessage = isValidateMsg.errorMessages;
        commitAddNotification(store, {
          messageKey: errorMessage,
          color: 'error',
        });
      } else {
        isLoading.value = false;
        isPassValidation.value = true;
        const changedDateTypeCSVData = updateCSVFileDateFormatType(
          changedCsvData.value
        );
        parsedCSVData.value = changedDateTypeCSVData;
        isDisableSdsBulkCsvDialog.value = hideParentModal;
      }
    };

    const parseCSV = (file: File): Promise<csvItem[]> => {
      return new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = function (e) {
          const csvResult = e?.target?.result as ArrayBuffer;
          const uint8Array = new Uint8Array(csvResult);

          let detectedEncoding = chardet.detect(uint8Array);

          if (!detectedEncoding || detectedEncoding === 'ISO-8859-1') {
            detectedEncoding = 'UTF-8';
          }

          let decodedData = iconv.decode(
            Buffer.from(csvResult),
            detectedEncoding
          );
          if (decodedData.charCodeAt(0) === 0xfeff) {
            decodedData = decodedData.slice(1);
          }

          try {
            Papa.parse(decodedData, {
              header: true,
              skipEmptyLines: true,
              encoding: 'UTF-8',
              complete: function (results: ParseResult) {
                const normalizedData = results.data.map(
                  (row: { [s: string]: unknown } | ArrayLike<unknown>) => {
                    const normalizedRow = {};
                    for (const [key, value] of Object.entries(row)) {
                      normalizedRow[key] =
                        typeof value === 'string'
                          ? value.normalize('NFC')
                          : value;
                    }
                    return normalizedRow;
                  }
                );
                resolve(normalizedData);
              },
              error: function (error: Error) {
                reject(error);
              },
            });
          } catch (error) {
            reject(error);
          }
        };
        reader.onerror = function () {
          reject(new Error('Failed to read file'));
        };
        reader.readAsArrayBuffer(file);
      });
    };

    const updateCSVFileDateFormatType = (csvDatas: csvItem[]) => {
      return csvDatas.map((data) => {
        let {
          リスクアセスメント実施日: risk_assess_date,
          サプライヤーへの確認日: supplier_confirmation_date,
        } = data;

        // Format リスクアセスメント実施日 if it exists and is not already in YYYY-MM-DD format
        if (risk_assess_date && !/^\d{4}-\d{2}-\d{2}$/.test(risk_assess_date)) {
          const date = new Date(risk_assess_date);
          risk_assess_date =
            date.getFullYear() +
            '-' +
            String(date.getMonth() + 1).padStart(2, '0') +
            '-' +
            String(date.getDate()).padStart(2, '0');
        }

        // Format サプライヤーへの確認日 if it exists and is not already in YYYY-MM-DD format
        if (
          supplier_confirmation_date &&
          !/^\d{4}-\d{2}-\d{2}$/.test(supplier_confirmation_date)
        ) {
          const date = new Date(supplier_confirmation_date);
          supplier_confirmation_date =
            date.getFullYear() +
            '-' +
            String(date.getMonth() + 1).padStart(2, '0') +
            '-' +
            String(date.getDate()).padStart(2, '0');
        }

        // Return the updated data object
        return {
          ...data,
          リスクアセスメント実施日: risk_assess_date,
          サプライヤーへの確認日: supplier_confirmation_date,
        };
      });
    };

    // Helper function to compare two sets
    function areSetsEqual(set1: Set<string>, set2: Set<unknown>) {
      if (set1.size !== set2.size) return false;
      for (const item of set1) {
        if (!set2.has(item)) return false;
      }
      return true;
    }

    function fixStr(str: string): string {
      return str
        .replace(/[\u003F\uFFFD]{2,}/g, '\u3231') // ?? or �� → ㈱ (multiple ?/�)
        .replace(/[\u003F\uFFFD]/g, '\u3231') // Default: ? or � → ㈱
        .replace(/[\u2212\uFF0D]/g, '\u002D') // − or － → -
        .replace(/[\uFF1B\u003B]/g, '\uFF1B') // ; (U+003B) → ； (U+FF1B, full-width)
        .replace(/\s+/g, ' ') // Collapse multiple spaces
        .replace(/ _/g, '_') // Remove space before underscore
        .normalize('NFC') // Unicode normalization
        .trim();
    }

    function isValidDateFormat(dateString: string) {
      // Regular expression to match YYYY-MM-DD, YYYY/MM/DD, or YYYY/M/D formats
      const dateRegex =
        /^\d{4}([-/])(0?[1-9]|1[0-2])\1(0?[1-9]|[12][0-9]|3[01])$/;

      // Test if the string matches the pattern
      if (!dateRegex.test(dateString)) {
        return false;
      }

      // Additional check for valid dates (like February 30th)
      const separator = dateString.includes('-') ? '-' : '/';
      const parts = dateString.split(separator);
      const year = parseInt(parts[0], 10);
      const month = parseInt(parts[1], 10);
      const day = parseInt(parts[2], 10);

      // Create a date object and check if components match
      const date = new Date(year, month - 1, day);
      return (
        date.getFullYear() === year &&
        date.getMonth() === month - 1 &&
        date.getDate() === day
      );
    }

    const csvFileValidate = async (csvDatas: csvItem[]) => {
      const validationMsg: ValidationResult = {
        isError: false,
        errorMessages: '',
      };
      uploadProgress.value = 0;

      if (csvDatas.length > 5000) {
        validationMsg.isError = true;
        validationMsg.errorMessages = `${$t(m.csvDateLimit)}`;
        isLoading.value = false;
        return validationMsg;
      }

      totalChangedNumber.value = csvDatas.length;
      nameChangedNumber.value = 0;
      riskAssessDateChangedNumber.value = 0;
      supplierConfirmationDateChangedNumber.value = 0;
      departmentChangedNumber.value = 0;
      tagChangedNumber.value = 0;
      productCodeChangedNumber.value = 0;
      uploadProgress.value = 10;

      if (isSelectedWholeSdses.value) {
        const requestFilterParams = convertFilterParamsToRequest(
          currentFilterParams.value
        );
        await fetchCompanySdses({
          companyId: readCompanyId(store),
          data: {
            ...requestFilterParams,
            sortState: sortState.value,
            keyword_list: keywordList.value,
            limit: 5000,
          },
        });
      }

      uploadProgress.value = 30;

      for (const csvData of csvDatas) {
        let isAdded = false;

        if (!('ファイルの固有ID' in csvData)) {
          validationMsg.isError = true;
          validationMsg.errorMessages = `${$t(m.encodeTypeInvalid)}`;
          isLoading.value = false;
          uploadProgress.value = 0;
          return validationMsg;
        }
        if (!csvData?.ファイルの固有ID) {
          validationMsg.isError = true;
          validationMsg.errorMessages = `${$t(m.sdsIdIsNotNull)}`;
          isLoading.value = false;
          uploadProgress.value = 0;
          return validationMsg;
        }

        const storedSds = isSelectedWholeSdses.value
          ? wholeSds.value.filter(
              (sds: Sds) => sds.uuid === csvData?.ファイルの固有ID
            )
          : sdses.value.filter(
              (sds: Sds) => sds.uuid === csvData?.ファイルの固有ID
            );

        if (!storedSds.length) {
          validationMsg.isError = true;
          validationMsg.errorMessages = `${$t(m.sdsIdIsNotExist)}`;
          isLoading.value = false;
          uploadProgress.value = 0;
          return validationMsg;
        }

        uploadProgress.value = 40;

        const pdfName = csvData?.PDFのファイル名 ?? '';
        const riskAssessDate =
          csvData?.リスクアセスメント実施日 === ''
            ? null
            : csvData?.リスクアセスメント実施日;
        const supplierConfirmationDate =
          csvData?.サプライヤーへの確認日 === ''
            ? null
            : csvData?.サプライヤーへの確認日;
        const csvTags =
          csvData?.タグ === ''
            ? []
            : csvData?.タグ.normalize('NFC').trim().split(',');
        const csvDepartments =
          csvData?.担当部署 === ''
            ? []
            : csvData?.担当部署.normalize('NFC').trim().split(',');
        const csvProdutCodes =
          csvData?.製品コード === ''
            ? []
            : csvData?.製品コード.normalize('NFC').trim().split(',');

        if (!pdfName || pdfName.trim() === '') {
          validationMsg.isError = true;
          validationMsg.errorMessages = `${$t(m.sdsNameIsNotNull)}`;
          isLoading.value = false;
          uploadProgress.value = 0;
          return validationMsg;
        }
        if (pdfName.split('.').pop()?.toLowerCase() !== 'pdf') {
          validationMsg.isError = true;
          validationMsg.errorMessages = `${$t(m.sdsFileIsNotPdf)}`;
          isLoading.value = false;
          uploadProgress.value = 0;
          return validationMsg;
        }
        if (fixStr(pdfName) !== fixStr(storedSds[0]['name'])) {
          console.log(
            'csvPdfName:',
            pdfName.normalize('NFC').trim(),
            'databasePdfName:',
            storedSds[0]['name'].normalize('NFC').trim()
          );
          nameChangedNumber.value += 1;
          !isAdded && changedCsvData.value.push(csvData);
          isAdded = true;
        }

        // riskAssessDate validation
        if (riskAssessDate && !isValidDateFormat(riskAssessDate)) {
          validationMsg.isError = true;
          validationMsg.errorMessages = `${$t(m.sdsRiskAssessDateType)}`;
          isLoading.value = false;
          uploadProgress.value = 0;
          return validationMsg;
        }

        if (riskAssessDate !== storedSds[0]['assessed_at']) {
          riskAssessDateChangedNumber.value += 1;
          !isAdded && changedCsvData.value.push(csvData);
          isAdded = true;
        }

        // supplierConfirmationDate validation
        if (
          supplierConfirmationDate &&
          !isValidDateFormat(supplierConfirmationDate)
        ) {
          validationMsg.isError = true;
          validationMsg.errorMessages = `${$t(
            m.sdsSupplierConfirmationDateType
          )}`;
          isLoading.value = false;
          uploadProgress.value = 0;
          return validationMsg;
        }

        if (
          supplierConfirmationDate !== storedSds[0]['supplier_confirmed_at']
        ) {
          supplierConfirmationDateChangedNumber.value += 1;
          !isAdded && changedCsvData.value.push(csvData);
          isAdded = true;
        }

        uploadProgress.value = 50;

        // department validation
        csvDepartments.forEach((department) => {
          if (department) {
            if (/^[^a-zA-Z0-9\u3040-\u30FF\u4E00-\u9FFF]/.test(department)) {
              console.log(department);
              validationMsg.isError = true;
              validationMsg.errorMessages = `${$t(
                m.sdsDepartmentCharatorIssue
              )}`;
              isLoading.value = false;
              uploadProgress.value = 0;
              return validationMsg;
            }

            const isDepartmetns = companyDepartments.value.filter(
              (companyDepartment) =>
                companyDepartment.name.normalize('NFC').trim() ===
                department.normalize('NFC').trim()
            );
            if (!isDepartmetns.length) {
              validationMsg.isError = true;
              validationMsg.errorMessages = `${$t(m.sdsDepartmentNonExist)}`;
              isLoading.value = false;
              uploadProgress.value = 0;
              return validationMsg;
            }

            if (
              hasPermission(P.SDS_EDIT_OWN_DEPARTMENT) &&
              !hasPermission(P.SDS_EDIT_OTHER_DEPARTMENT)
            ) {
              const userDepartments = store.state.main.userProfile.departments;
              const isBelongIntoUserDepartments = userDepartments.filter(
                (userDepartment) => userDepartment.name === department
              );
              if (!isBelongIntoUserDepartments.length) {
                validationMsg.isError = true;
                validationMsg.errorMessages = `${$t(m.sdsDepartmentNonEdit)}`;
                isLoading.value = false;
                uploadProgress.value = 0;
                return validationMsg;
              }
            }
          }
        });

        const currentDepartmentsNameArray = storedSds[0].departments.map(
          (currDepartment: Department) =>
            currDepartment.name.normalize('NFC').trim()
        );
        if (
          !areSetsEqual(
            new Set(csvDepartments),
            new Set(currentDepartmentsNameArray)
          )
        ) {
          departmentChangedNumber.value += 1;
          !isAdded && changedCsvData.value.push(csvData);
          isAdded = true;
        }

        uploadProgress.value = 60;

        // tag validation
        csvTags.forEach((tag) => {
          if (tag) {
            if (tag.length > 45) {
              validationMsg.isError = true;
              validationMsg.errorMessages = `${$t(m.sdsTagNameIsNotOver45)}`;
              isLoading.value = false;
              uploadProgress.value = 0;
              return validationMsg;
            }
            const isTags = tags.value.filter(
              (companyTag) =>
                companyTag.name.normalize('NFC').trim() ===
                tag.normalize('NFC').trim()
            );
            if (!isTags.length) {
              validationMsg.isError = true;
              validationMsg.errorMessages = `${$t(m.sdsTagNameInvalid)}`;
              isLoading.value = false;
              uploadProgress.value = 0;
              return validationMsg;
            }
          }
        });
        const currentTagsNameArray = storedSds[0].tags.map((currTag: Tag) =>
          currTag.name.normalize('NFC').trim()
        );
        if (!areSetsEqual(new Set(csvTags), new Set(currentTagsNameArray))) {
          tagChangedNumber.value += 1;
          !isAdded && changedCsvData.value.push(csvData);
          isAdded = true;
        }

        uploadProgress.value = 70;

        // product code validation
        const currentProductCodesNameArray = storedSds[0].product_codes.map(
          (currProdCode: ProductCode) =>
            currProdCode.product_code.normalize('NFC').trim()
        );
        if (
          !areSetsEqual(
            new Set(csvProdutCodes),
            new Set(currentProductCodesNameArray)
          )
        ) {
          productCodeChangedNumber.value += 1;
          !isAdded && changedCsvData.value.push(csvData);
          isAdded = true;
        }
        uploadProgress.value = 100;
      }

      return validationMsg;
    };

    const resetStatuses = () => {
      resetSelectedSdses();
      resetPagenation();
    };

    const handleChangeKeywords = async () => {
      resetStatuses();
      await fetchSdses();
    };

    const fetchSdses = async () => {
      const requestFilterParams = convertFilterParamsToRequest(
        currentFilterParams.value
      );

      await Promise.all([
        //TODO: useSdsのanyが取れたら外す
        (
          fetchCompanySdsesCount as ActualUseSdsComposable['fetchCompanySdsesCount']
        )({
          companyId: readCompanyId(store),
          data: {
            ...requestFilterParams,
            keyword_list: keywordList.value,
          },
        }),

        (fetchCompanySdses as ActualUseSdsComposable['fetchCompanySdses'])({
          companyId: readCompanyId(store),
          data: {
            ...requestFilterParams,
            limit: limit.value,
            page: page.value - 1,
            sortState: sortState.value,
            keyword_list: keywordList.value,
          },
        }),

        (
          fetchCompanySdsesCountWithCondition as ActualUseSdsComposable['fetchCompanySdsesCountWithCondition']
        )({
          companyId: readCompanyId(store),
          data: {
            ...requestFilterParams,
            keyword_list: keywordList.value,
          },
        }),
      ]);
    };

    const applyFilterParams = async () => {
      applyFormFilterParams();
      resetStatuses();
      isSdsFilterOpen.value = false;
      isLoading.value = true;
      try {
        await fetchSdses();
      } finally {
        isLoading.value = false;
      }
    };

    const resetFilters = (): void => {
      updateFormFilterParam('tagIds', []);
      updateFormFilterParam('statusGroupId', []);
      updateFormFilterParam('uploadUsers', []);
      updateFormFilterParam('departmentUuids', []);
      updateFormFilterParam('dynamicListIds', []);
      updateFormFilterParam('sdsName', '');
      updateFormFilterParam('productName', '');
      updateFormFilterParam('manufacturerName', '');
      updateFormFilterParam('productCode', '');
      updateFormFilterParam('revisedAtStartDate', '');
      updateFormFilterParam('revisedAtEndDate', '');
      updateFormFilterParam('createdAtStartDate', '');
      updateFormFilterParam('createdAtEndDate', '');
      updateFormFilterParam('isLatestOnly', false);
      applyFilterParams();
    };

    const filterSdsesAndShowSdsDetail = async (uuid: string): Promise<void> => {
      // preload sds detail to add the name to keywordList
      await doFetchCompanySds(uuid);
      keywordList.value.push(sds.value.name);
      currentIndex.value = sdses.value.findIndex((x) => x.uuid === uuid);

      // fetch a filtered sdses list after sds.value.name is added to keywordList filter
      await fetchSdses();

      // Open SDS detail modal when the associated SDS is found in sdses
      const item = sdses.value.find((x) => x.uuid === uuid);
      if (item) {
        showSdsDetail(item, sdses.value.indexOf(item));
      }
    };

    onMounted(async (): Promise<void> => {
      //export queryがあればダウンロード処理を行う
      await downloadExportSdses();

      window.onbeforeunload = confirmSave;

      isLoading.value = true;

      try {
        await Promise.all([
          getCompanyDepartments(),
          fetchDynamicLists(),
          fetchUploadUsers(),
          getCompanyTag(),
          fetchCompanyExportOperations(readCompanyId(store)),
        ]);

        const uuid = router.currentRoute.query.uuid;
        if (uuid && typeof uuid === 'string') {
          await filterSdsesAndShowSdsDetail(uuid);
        } else {
          await fetchSdses();
        }
      } finally {
        isLoading.value = false;
      }
    });

    return {
      resetFilters,
      sortState,
      toggleSort,
      companyUploadUsers,
      keywordList,
      pdfBlob,
      pdfName,
      limit,
      total,
      uploadProgress,
      page,
      statusList,
      pdfDisplayOptions,
      sds,
      currentFilterParams,
      formFilterParams,
      hasFilterParams,
      statusOptions,
      userOptions,
      tagOptions,
      departmentOptions,
      dynamicListOptions,
      updateFormFilterParam,
      removeFilterParams,
      handleExportSubmit,
      applyFilterParams,
      handleChangeKeywords,
      sdses,
      wholeSds,
      selectedSdses,
      isSelectedAllSdses,
      isSelectedIndeterminateSdses,
      isSelectedWholeSdses,
      toggleSelectedSds,
      toggleAllSelectedSdses,
      toggleWholeSelectedSdses,
      resetSelectedSdses,
      isLoading,
      isEditing,
      isDownloadable,
      showSdsDetailView,
      isVisibleCSVValidationDialog,
      isVisibleCsvBulkUpdateProcessingDialog,
      totalChangedNumber,
      nameChangedNumber,
      riskAssessDateChangedNumber,
      supplierConfirmationDateChangedNumber,
      departmentChangedNumber,
      tagChangedNumber,
      productCodeChangedNumber,
      isDisableSdsBulkCsvDialog,
      productFormItems,
      materialFormItems,
      casFormItems,
      showPrevSds,
      showNextSds,
      hasPrevSds,
      hasNextSds,
      showSdsDetail,
      doDeleteCompanySdses,
      doUpdateCompanySds,
      cancelEdit,
      resetPagenation,
      fetchSdses,
      doFetchCompanySds,
      doFetchPdf,
      exportCreateSimple,
      exportCreateSimpleV3,
      dialogShow,
      cancelExportCreateSimple,
      canExportCreateSimpleCount,
      canExportCreateSimpleCountV3,
      dynamicLists,
      uploadUsers,
      tags,
      companyDepartments,
      fetchDynamicLists,
      editDynamicListResult,
      addDynamicListResult,
      deleteDynamicListResult,
      activeSds,
      isSdsFilterOpen,
      toggleSdsFilter,
      isChange,
      isPassValidation,
      updateIsPassValidation,
      updateSelectedSdses,
      doDownloadSelectedSdsesCSV,
      doUploadSelectedSdsesCSV,
      handleFileUpload,
      handleUploadProgressUpdate,
      updateisVisibleCSVValidationDialog,
      hasPermission,
      P,
      handleClickProductName,
      handleClickManufacturerName,
      handleClickProductCode,
      handleClickTag,
      handleClickDepartment,
      handleClickStatus,
      exportOperations,
      sharedMessages,
      m,
    };
  },
});
</script>
