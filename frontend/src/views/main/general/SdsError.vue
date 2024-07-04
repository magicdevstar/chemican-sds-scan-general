<template>
  <div>
    <v-main class="d-flex flex-row fill-height pt-0">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row align-start">
          <v-combobox
            v-model="keywordList"
            class="custom-form-item"
            label="ファイル名/製品名/化学物質名/CAS番号/法令名/細則名から検索できます"
            hint="Enterキーを押して、キーワードを確定してください。キーワードは複数入力することができます。"
            prepend-inner-icon="mdi-magnify"
            outlined
            multiple
            dense
            chips
            small-chips
            deletable-chips
            :disabled="isLoadingSdses"
            @change="
              resetPagenation(),
                fetchCompanySdses(),
                fetchCompanySdsesCountWithCondition()
            "
          />

          <v-btn
            class="ml-5 custom-form-item"
            outlined
            :disabled="isLoadingSdses"
            @click="
              resetPagenation(),
                fetchCompanySdses(),
                fetchCompanySdsesCountWithCondition()
            "
          >
            検索する
          </v-btn>
          <v-btn
            class="ml-5 custom-form-item"
            outlined
            :disabled="isLoadingSdses"
            @click="
              resetSearchForm(),
                resetPagenation(),
                fetchCompanySdses(),
                fetchCompanySdsesCountWithCondition()
            "
          >
            リセット
          </v-btn>
          <v-spacer></v-spacer>
          <div
            class="d-flex flex-row align-start text-start pdf-display-selector"
          >
            <v-subheader class="text-no-wrap">PDFの表示</v-subheader>
            <v-select
              v-model="selectedPdfDisplayOption"
              class="custom-form-item overflow-visible"
              :items="pdfDisplayOptions"
              item-text="name"
              item-value="value"
              hide-details
              dense
              outlined
            >
            </v-select>
          </div>
        </div>

        <div class="d-flex flex-row fill-height">
          <div
            class="col sds-list-table mr-2"
            :class="{
              'col-12': selectedPdfDisplayOption === 'none',
              'col-6': selectedPdfDisplayOption === 'default',
              'col-8': selectedPdfDisplayOption === 'min',
              'col-5': selectedPdfDisplayOption === 'max',
            }"
          >
            <CompanySdsTable
              class="mt-2"
              :items-per-page.sync="limit"
              :page.sync="page"
              :total="total"
              :safety-data-sheets.sync="reconfirmationSds"
              :all-sds-check.sync="allSdsCheck"
              :active-sds-id="activeSds.uuid"
              @showSdsDetail="showSdsDetail"
              @showPdf="showPdf"
              @fetchItems="
                fetchCompanySdses(), fetchCompanySdsesCountWithCondition()
              "
            />
          </div>
          <v-card
            class="mt-4 ml-2"
            :class="{
              'd-none': selectedPdfDisplayOption === 'none',
              'col-6': selectedPdfDisplayOption === 'default',
              'col-4': selectedPdfDisplayOption === 'min',
              'col-7': selectedPdfDisplayOption === 'max',
            }"
          >
            <PdfViewer
              v-if="selectedPdfDisplayOption != 'none'"
              class="sds-pdf-container"
              :pdf="pdfBlob"
              :file-name="pdfName"
              :pdpage-scalef-app="pdpageScalefApp"
            />
          </v-card>
        </div>
      </div>

      <BottomSheet
        :selected-sdses="selectedSdses"
        :is-downloadable="false"
        @delete="deleteSelectedSds"
      />
    </v-main>

    <SdsTableDrawer
      v-if="showSdsDetailView"
      :is-editing.sync="isEditing"
      :is-loading-sds="isLoadingSds"
      :status-list="statusList"
      :show-sds-detail-view.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :uuid="activeSds.uuid"
      :status-id.sync="activeSds.status_id"
      :published-at.sync="activeSds.published_at"
      :revised-at.sync="activeSds.revised_at"
      :created-at="activeSds.created_at"
      :updated-at="activeSds.updated_at"
      :name.sync="activeSds.name"
      :products.sync="activeSds.sds_products"
      :note.sync="activeSds.note"
      :admin-note.sync="activeSds.admin_note"
      :sds-section8-list.sync="activeSds.sds_section8_list"
      :un-number.sync="activeSds.sds_section14.un_number"
      :has-prev-sds="hasPrevSds"
      :has-next-sds="hasNextSds"
      :product-form-items.sync="productFormItems"
      :material-form-items="[]"
      :cas-form-items="[]"
      :file-tags="activeSds.tags"
      :departments.sync="activeSds.departments"
      :company-departments="companyDepartments"
      :supplier-confirmed-at.sync="activeSds.supplier_confirmed_at"
      :assessed-at.sync="activeSds.assessed_at"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanySds="
        (newTags, newDepartments) =>
          doUpdateCompanySds(activeSds, newTags, newDepartments)
      "
      @cancelEdit="fetchCompanySds(activeSds.uuid)"
      @openReanalysisSdsModal="openReanalysisSdsModal(activeSds.uuid)"
    />
    <v-dialog v-model="reanalysisSdsModalShow" width="500">
      <v-card>
        <v-card-title>
          <span class="text-h5 mb-2">再データ化依頼</span>
        </v-card-title>
        <v-card-text>
          <p class="mb-3">問題のあった項目、不足点を記入してください</p>
          <v-textarea
            v-model="reanalysisSdsComment.comment"
            outlined
            name="input"
            hide-details="auto"
          ></v-textarea>
        </v-card-text>
        <v-card-actions>
          <v-btn color="gray" text @click="closeReanalysisSdsModal">
            キャンセル
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="reanalysisSdsComment.comment === ''"
            color="primary"
            text
            @click="reanalysisSds()"
          >
            再データ化依頼
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script lang="ts">
import { computed, defineComponent, onMounted, ref, watch } from 'vue';
import { NavigationGuardNext, Route } from 'vue-router';
import { StatusId } from '@/lib/enum';
import { pdfDisplayOptions, statusList } from '@/lib/formItem';
import { store } from '@/store/index';
import {
  dispatchCreateReanalysisSds,
  dispatchDeleteCompanySdses,
  dispatchGetCompanySds,
  dispatchGetCompanySdsPdf,
  dispatchGetCompanySdses,
  dispatchGetCompanySdsesCount,
  dispatchUpdateReconfirmationSds,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import { commitSetCompany } from '@/store/main/mutations';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import CompanySdsTable from '@/views/components/views/dashboard/CompanySdsTableReconfirmation.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';
import { useDepartmentComposable } from '@/views/composables/main/general/useDepartment';
import { ReconfirmationSds, SdsResponse } from '@/interfaces/api/general/sds';
import { Department } from '@/interfaces/model/general/department';
import { TagResponse } from '@/interfaces/model/general/tag';

const DefaultReconfirmationSds: ReconfirmationSds = {
  check: false,
  comment: '',
  comment_created_at: '',
  departments: [],
  tags: [],
  created_user: null,
  dynamic_list_result: [],
  sds_section8_list: [],
  sds_section14: {
    id: 0,
    sds_id: '',
    un_number: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  },
  sds_products: [],
  sds_type: {
    id: 0,
    sds_id: '',
    language_id: 0,
    is_embedded: false,
    fee: 0,
    comment: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  },
  assistant_log_cross_checks: [],
  id: 0,
  uuid: '',
  replaced_name: '',
  name: '',
  note: '',
  admin_note: '',
  status_id: 0,
  timestamp: 0,
  created_by: '',
  updated_by: '',
  company_id: '',
  published_at: null,
  revised_at: null,
  supplier_confirmed_at: null,
  assessed_at: null,
  created_at: '',
  deleted_at: null,
  updated_at: '',
};

export default defineComponent({
  components: {
    BottomSheet,
    CompanySdsTable,
    SdsTableDrawer,
    PdfViewer,
  },
  beforeRouteLeave(to: Route, from: Route, next: NavigationGuardNext): void {
    if (this.isEditing) {
      const isAllowed: boolean = window.confirm(
        '編集中の作業は保存されませんが、よろしいですか？'
      );
      if (isAllowed) {
        next();
      }
    } else {
      next();
    }
  },
  setup() {
    const allSdsCheck = ref<boolean>(false);
    const showSdsDetailView = ref<boolean>(false);
    const selectedPdfDisplayOption = ref<string>('none');
    const pdfBlob = ref<string>('');
    const pdfName = ref<string>('');
    const reconfirmationSds = ref<ReconfirmationSds[]>([]); // SDS一覧表示用データ
    const activeSds = ref<ReconfirmationSds>(DefaultReconfirmationSds);
    const keywordList = ref<string[]>([]);
    const total = ref<number>(0);
    const page = ref<number>(1);
    const limit = ref<number>(50);
    const productFormItems = ref<Array<{ text: string; value: number }>>([]);
    const currentIndex = ref(0);
    const isLoadingSdses = ref<boolean>(false);
    const isLoadingSds = ref<boolean>(false);
    const isEditing = ref<boolean>(false);
    const reanalysisSdsModalShow = ref<boolean>(false);
    const reanalysisSdsComment = ref<{
      comment: string;
      sds_id: string;
    }>({
      comment: '',
      sds_id: '',
    });
    const { getCompanyDepartments, companyDepartments } =
      useDepartmentComposable();

    watch(allSdsCheck, (next) => {
      reconfirmationSds.value.forEach((row) => (row.check = next));
    });

    watch(selectedPdfDisplayOption, (next) => {
      if (next === 'none') {
        activeSds.value = DefaultReconfirmationSds;
      }
    });

    watch(showSdsDetailView, (next) => {
      if (next === false) {
        activeSds.value = DefaultReconfirmationSds;
      }
    });

    const selectedSdses = computed(() => {
      return reconfirmationSds.value.filter((row) => row.check === true);
    });

    const bindSdsData = (item: ReconfirmationSds): void => {
      activeSds.value = item;
    };

    const resetPagenation = (): void => {
      page.value = 1;
    };

    const resetSearchForm = (): void => {
      keywordList.value = [];
    };

    const hasPrevSds = computed((): boolean => {
      return currentIndex.value > 0;
    });

    const hasNextSds = computed((): boolean => {
      return currentIndex.value < reconfirmationSds.value.length - 1;
    });

    const showPrevSds = async (): Promise<void> => {
      const index = currentIndex.value - 1;

      showSdsDetail(reconfirmationSds.value[index], index);
    };

    const showNextSds = async (): Promise<void> => {
      const index = currentIndex.value + 1;

      showSdsDetail(reconfirmationSds.value[index], index);
    };

    const showSdsDetail = async (
      item: ReconfirmationSds,
      index: number
    ): Promise<void> => {
      // 一旦ビューを出す
      showSdsDetailView.value = true;
      isLoadingSds.value = true;
      activeSds.value = item;

      await fetchCompanySds(item.uuid);
      await fetchPdfData(item.uuid);

      selectedPdfDisplayOption.value = 'none';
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

      isLoadingSds.value = false;
    };

    const showPdf = async (item: ReconfirmationSds): Promise<void> => {
      await fetchPdfData(item.uuid);

      selectedPdfDisplayOption.value = 'max';
      showSdsDetailView.value = false;
      pdfName.value = item.name;
      activeSds.value = item;
    };

    const pdpageScalefApp = computed((): string => {
      return selectedPdfDisplayOption.value == 'max'
        ? 'page-width'
        : 'page-fit';
    });

    const fetchPdfData = async (fileUuid: string): Promise<void> => {
      const res = await dispatchGetCompanySdsPdf(store, {
        companyId: store.state.main.company.uuid,
        fileUuid: fileUuid,
      });
      if (res) {
        pdfBlob.value = `data:application/pdf;base64,${res.data.data}`;
      }
    };

    const createReconfirmationSds = (sds: SdsResponse): ReconfirmationSds => {
      // ステータスに応じて表示するコメント情報を切り替える
      let comment = '';
      let comment_created_at = '';
      if (
        sds.status_id === StatusId.ERROR.value &&
        sds.assistant_log_cannot_analysis &&
        sds.assistant_log_cannot_analysis.length > 0
      ) {
        const recentCannotAnalysis =
          sds.assistant_log_cannot_analysis.reverse()[0];
        comment = recentCannotAnalysis.comment;
        comment_created_at = recentCannotAnalysis.created_at;
      } else if (
        sds.status_id === StatusId.ERROR_RECONFIRMATION.value &&
        sds.assistant_log_reconfirmation &&
        sds.assistant_log_reconfirmation.length > 0
      ) {
        const recentReconfirmation =
          sds.assistant_log_reconfirmation.reverse()[0];
        comment = recentReconfirmation.comment;
        comment_created_at = recentReconfirmation.created_at;
      }

      return {
        ...sds,
        sds_section14: sds.sds_section14 || {
          id: 0,
          sds_id: '',
          un_number: '',
          created_at: '',
          updated_at: '',
          deleted_at: null,
        }, // TODO:nullが返ってくることがあるが、型を直すと影響が大きすぎるため初期値設定としている
        check: false,
        comment: comment,
        comment_created_at: comment_created_at,
      };
    };

    const fetchCompanySds = async (sdsId: string): Promise<void> => {
      const res = await dispatchGetCompanySds(store, {
        sdsId: sdsId,
        companyId: store.state.main.company.uuid,
      });

      if (res) {
        bindSdsData(createReconfirmationSds(res.data.sds));
      }
    };

    const fetchCompanySdses = async (): Promise<void> => {
      reconfirmationSds.value.splice(0);

      const res = await dispatchGetCompanySdses(store, {
        companyId: store.state.main.company.uuid,
        limit: limit.value,
        page: page.value - 1,
        keywordList: keywordList.value,
        statusIdList: [
          StatusId.ERROR.value,
          StatusId.ERROR_RECONFIRMATION.value,
        ],
        sortState: { status: 'desc' }, // 要確認を先頭に表示する
        userIdList: [],
        tagIdList: [],
        departmentIdList: [],
        sdsName: '',
        productName: '',
        revisedAtStartDate: '',
        revisedAtEndDate: '',
        createdAtStartDate: '',
        createdAtEndDate: '',
        hasProduct: true,
        hasSection1: false,
        hasSection2: false,
        hasSection3: true,
        hasSection8: false,
        hasSection8Acgih: false,
        hasSection8Jsoh: false,
        hasSection8DnelDmel: false,
        hasSection9: false,
        hasSection14: true,
        hasSection15: false,
        hasAssistantLogCannotAnalysis: true,
        hasAssistantLogReconfirmation: true,
      });
      if (res) {
        reconfirmationSds.value.splice(0);
        reconfirmationSds.value.push(
          ...res.data.sdses.map((sds) => createReconfirmationSds(sds))
        );
      }
    };

    const fetchCompanySdsesCountWithCondition = async (): Promise<void> => {
      isLoadingSdses.value = true;

      const res = await dispatchGetCompanySdsesCount(store, {
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
        statusIdList: [
          StatusId.ERROR.value,
          StatusId.ERROR_RECONFIRMATION.value,
        ],
      });
      if (res) {
        total.value = res.data.total;
      }

      isLoadingSdses.value = false;
    };

    const fetchCompanySdsesCount = async (): Promise<void> => {
      const res = await dispatchGetCompanySdsesCount(store, {
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
      });
      if (res) {
        commitSetCompany(store, {
          ...readCompany(store),
          uploaded_file_number: res.data.total,
        });
      }
    };

    // 編集可能なSDS項目のみ更新する
    const doUpdateCompanySds = async (
      data: ReconfirmationSds,
      tags: TagResponse[],
      departments: Department[]
    ): Promise<void> => {
      await dispatchUpdateReconfirmationSds(store, {
        companyId: store.state.main.company.uuid,
        sdsId: data.uuid,
        form: {
          department_id_list: departments.map((v) => v.uuid),
          tag_id_list: tags.map((v) => v.id),
          note: data.note,
        },
      });

      await fetchCompanySdses();
      await fetchCompanySdsesCount();
      await fetchCompanySdsesCountWithCondition();
      await fetchCompanySds(data.uuid);
    };

    const deleteCompanySds = async (uuidList: Array<string>): Promise<void> => {
      const res = await dispatchDeleteCompanySdses(store, {
        companyId: store.state.main.company.uuid,
        form: {
          sds_uuid_list: uuidList,
        },
      });
      if (res) {
        await fetchCompanySdses();
        await fetchCompanySdsesCount();
        await fetchCompanySdsesCountWithCondition();
      }
    };

    const deleteSelectedSds = async (): Promise<void> => {
      const uuidList = selectedSdses.value.map((s) => s.uuid);
      await deleteCompanySds(uuidList);
    };

    const deleteSds = async (fileUuid: string): Promise<void> => {
      await deleteCompanySds([fileUuid]);
    };

    const confirmSave = (event): void => {
      if (isEditing.value) {
        event.preventDefault();
        event.returnValue = '編集中の作業は保存されませんが、よろしいですか？';
      }
    };

    const openReanalysisSdsModal = (sdsId: string): void => {
      reanalysisSdsModalShow.value = true;
      reanalysisSdsComment.value = {
        comment: '',
        sds_id: sdsId,
      };
    };
    const closeReanalysisSdsModal = (): void => {
      reanalysisSdsModalShow.value = false;
    };

    const reanalysisSds = async (): Promise<void> => {
      const payload = {
        sdsId: reanalysisSdsComment.value.sds_id,
        comment: reanalysisSdsComment.value.comment,
      };
      await dispatchCreateReanalysisSds(store, payload);
      closeReanalysisSdsModal();
      await fetchCompanySdses();
      await fetchCompanySdsesCount();
      await fetchCompanySdsesCountWithCondition();
      await fetchCompanySds(reanalysisSdsComment.value.sds_id);
    };

    onMounted(async (): Promise<void> => {
      window.onbeforeunload = confirmSave;
      await fetchCompanySdses();
      await fetchCompanySdsesCount();
      await fetchCompanySdsesCountWithCondition();
      await getCompanyDepartments();
    });

    return {
      keywordList,
      pdfBlob,
      pdfName,
      limit,
      total,
      page,
      statusList,
      allSdsCheck,
      pdfDisplayOptions,
      reconfirmationSds,
      isLoadingSdses,
      isLoadingSds,
      isEditing,
      showSdsDetailView,
      pdpageScalefApp,
      productFormItems,
      selectedPdfDisplayOption,
      showPrevSds,
      showNextSds,
      hasPrevSds,
      hasNextSds,
      showPdf,
      showSdsDetail,
      deleteSelectedSds,
      deleteSds,
      resetPagenation,
      resetSearchForm,
      fetchCompanySdses,
      fetchCompanySdsesCount,
      fetchCompanySdsesCountWithCondition,
      fetchCompanySds,
      fetchPdfData,
      doUpdateCompanySds,
      activeSds,
      selectedSdses,
      reanalysisSdsModalShow,
      openReanalysisSdsModal,
      closeReanalysisSdsModal,
      reanalysisSdsComment,
      reanalysisSds,
      companyDepartments,
    };
  },
});
</script>
