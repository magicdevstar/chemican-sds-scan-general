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
              :active-sds-id="activeSdsId"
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
      :uuid="sdsDetailItem.uuid"
      :file-tags="sdsDetailItem.tags"
      :departments="sdsDetailItem.departments"

      :is-editing.sync="isEditing"
      :is-loading-sds="isLoadingSds"
      :status-list="statusList"
      :show-sds-detail-view.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :status-id.sync="sdsDetailItem.status_id"
      :published-at.sync="sdsDetailItem.published_at"
      :revised-at.sync="sdsDetailItem.revised_at"
      :created-at="sdsDetailItem.created_at"
      :updated-at="sdsDetailItem.updated_at"
      :name.sync="sdsDetailItem.name"
      :check="sdsDetailItem.check"
      :products.sync="sdsDetailItem.sds_products"
      :note.sync="sdsDetailItem.note"
      :admin-note.sync="sdsDetailItem.admin_note"
      :un-number.sync="sdsDetailItem.sds_section14.un_number"
      :has-prev-sds="hasPrevSds"
      :has-next-sds="hasNextSds"
      :product-form-items.sync="productFormItems"
      :material-form-items="[]"
      :cas-form-items="[]"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @deleteCompanySds="deleteSds(sdsDetailItem.uuid)"
      @cancelEdit="fetchCompanySds(sdsDetailItem.uuid)"
      @openReanalysisSdsModal="openReanalysisSdsModal(activeSdsId)"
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
import {
  computed,
  defineComponent,
  onMounted,
  reactive,
  ref,
  watch,
} from 'vue';
import { NavigationGuardNext, Route } from 'vue-router';
import { ReconfirmationSds, Sds } from '@/interfaces/model/general/sds';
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
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import { commitSetCompany } from '@/store/main/mutations';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import CompanySdsTable from '@/views/components/views/dashboard/CompanySdsTableReconfirmation.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';
import { NewSds } from '@/lib/constructor/model/general/sds';

interface CompanySds extends Sds {
  check: boolean;
}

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
    const companyFiles = ref<CompanySds[]>([]);
    const reconfirmationSds = ref<ReconfirmationSds[]>([]); // SDS一覧表示用データ
    const keywordList = ref<string[]>([]);
    const total = ref<number>(0);
    const page = ref<number>(1);
    const limit = ref<number>(50);
    const productFormItems = ref<Array<{ text: string; value: number }>>([]);
    const currentIndex = ref(0);
    const isLoadingSdses = ref<boolean>(false);
    const isLoadingSds = ref<boolean>(false);
    const isEditing = ref<boolean>(false);
    const activeSdsId = ref<string>('');
    const reanalysisSdsModalShow = ref<boolean>(false);
    const reanalysisSdsComment = ref<{
      comment: string;
      sds_id: string;
    }>({
      comment: '',
      sds_id: '',
    });

    watch(allSdsCheck, (next) => {
      reconfirmationSds.value.forEach((row) => (row.check = next));
    });

    watch(selectedPdfDisplayOption, (next) => {
      if (next === 'none') {
        activeSdsId.value = '';
      }
    });

    watch(showSdsDetailView, (next) => {
      if (next === false) {
        activeSdsId.value = '';
      }
    });

    const selectedSdses = computed(() => {
      // TODO: 今のところ下部メニューでSdsを使わざるをえない。データがずれるため、処理を見直す
      return companyFiles.value.filter((row) => row.check === true);
    });

    const sdsDetailItem = reactive<CompanySds>({ ...NewSds, check: false });

    const bindSdsData = (item: CompanySds): void => {
      sdsDetailItem.check = item.check;

      sdsDetailItem.id = item.id;
      sdsDetailItem.name = item.name;
      sdsDetailItem.uuid = item.uuid;
      sdsDetailItem.updated_by = item.updated_by;
      sdsDetailItem.timestamp = item.timestamp;
      sdsDetailItem.note = item.note;
      sdsDetailItem.admin_note = item.admin_note;
      sdsDetailItem.status_id = item.status_id;
      sdsDetailItem.company_id = item.company_id;
      sdsDetailItem.published_at = item.published_at;
      sdsDetailItem.revised_at = item.revised_at;

      sdsDetailItem.sds_section14 = item.sds_section14;
      sdsDetailItem.sds_products = item.sds_products;

      sdsDetailItem.created_at = item.created_at;
      sdsDetailItem.updated_at = item.updated_at;
      sdsDetailItem.deleted_at = item.deleted_at;

      sdsDetailItem.sds_products = item.sds_products;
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

    const showSdsDetail = async (item: ReconfirmationSds, index: number): Promise<void> => {
      // 一旦ビューを出す
      showSdsDetailView.value = true;
      activeSdsId.value = item.uuid;
      isLoadingSds.value = true;

      await fetchCompanySds(item.uuid);
      await fetchPdfData(item.uuid);

      selectedPdfDisplayOption.value = 'none';
      currentIndex.value = index;

      productFormItems.value.splice(0);
      productFormItems.value.push(
        ...sdsDetailItem.sds_products.map((x, idx) => {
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
      activeSdsId.value = item.uuid;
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

    const fetchCompanySds = async (sdsId: string): Promise<void> => {
      const res = await dispatchGetCompanySds(store, {
        sdsId: sdsId,
        companyId: store.state.main.company.uuid,
      });

      if (res) {
        bindSdsData({
          check: false,
          ...res.data.sds,
        });
      }
    };

    const fetchCompanySdses = async (): Promise<void> => {
      companyFiles.value.splice(0);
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
        sortState: { status: 'desc' },
        userIdList: [],
        tagIdList: [],
        departmentIdList: [],
        hasProduct: true,
        hasSection1: false,
        hasSection2: false,
        hasSection3: true,
        hasSection8: false,
        hasSection8Acgih: false,
        hasSection8Jsoh: false,
        hasSection8DnelDmel: false,
        hasSection9: false,
        hasSection14: false,
        hasSection15: false,
        hasAssistantLogCannotAnalysis: true,
        hasAssistantLogReconfirmation: true,
      });
      if (res) {
        companyFiles.value.splice(0);
        companyFiles.value.push(
          ...res.data.sdses.map((x) => {
            return { ...x, check: false };
          })
        );
        reconfirmationSds.value.splice(0);
        reconfirmationSds.value.push(
          ...res.data.sdses.map((sds) => {
            let comment = '';
            let comment_created_at = '';
            if (
              sds.status_id === StatusId.ERROR.value &&
              sds.assistant_log_cannot_analysis &&
              sds.assistant_log_cannot_analysis.length > 0
            ) {
              comment = sds.assistant_log_cannot_analysis[0].comment;
              comment_created_at =
                sds.assistant_log_cannot_analysis[0].created_at;
            } else if (
              sds.status_id === StatusId.ERROR_RECONFIRMATION.value &&
              sds.assistant_log_reconfirmation &&
              sds.assistant_log_reconfirmation.length > 0
            ) {
              comment = sds.assistant_log_reconfirmation[0].comment;
              comment_created_at =
                sds.assistant_log_reconfirmation[0].created_at;
            }
            return {
              check: false,
              name: sds.name,
              uuid: sds.uuid,
              status_id: sds.status_id,
              created_at: sds.created_at,
              comment: comment,
              comment_created_at: comment_created_at,
            };
          })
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
      sdsDetailItem,
      companyFiles,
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
      activeSdsId,
      selectedSdses,
      reanalysisSdsModalShow,
      openReanalysisSdsModal,
      closeReanalysisSdsModal,
      reanalysisSdsComment,
      reanalysisSds,
    };
  },
});
</script>
