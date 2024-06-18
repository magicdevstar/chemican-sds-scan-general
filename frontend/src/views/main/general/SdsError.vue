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
              class="custom-form-item overflow-visible"
              :items="pdfDisplayOptions"
              item-text="name"
              item-value="value"
              v-model="selectedPdfDisplayOption"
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
            v-bind:class="{
              'col-12': selectedPdfDisplayOption === 'none',
              'col-6': selectedPdfDisplayOption === 'default',
              'col-8': selectedPdfDisplayOption === 'min',
              'col-5': selectedPdfDisplayOption === 'max',
            }"
          >
            <CompanySdsTable
              class="mt-2"
              :itemsPerPage.sync="limit"
              :page.sync="page"
              :total="total"
              :safetyDataSheets.sync="companyFiles"
              :allSdsCheck.sync="allSdsCheck"
              @showSdsDetail="showSdsDetail"
              :active-sds="activeSds"
              @showPdf="showPdf"
              @fetchItems="
                fetchCompanySdses(), fetchCompanySdsesCountWithCondition()
              "
            />
          </div>
          <v-card
            class="mt-4 ml-2"
            v-bind:class="{
              'd-none': selectedPdfDisplayOption === 'none',
              'col-6': selectedPdfDisplayOption === 'default',
              'col-4': selectedPdfDisplayOption === 'min',
              'col-7': selectedPdfDisplayOption === 'max',
            }"
          >
            <PdfViewer
              class="sds-pdf-container"
              v-if="selectedPdfDisplayOption != 'none'"
              :pdf="pdfBlob"
              :fileName="pdfName"
              :pdpageScalefApp="pdpageScalefApp"
            />
          </v-card>
        </div>
      </div>

      <BottomSheet
        :selectedSdses="selectedSdses"
        :isDownloadable="false"
        @delete="deleteSelectedSds"
      />
    </v-main>

    <SdsTableDrawer
      v-if="showSdsDetailView"
      :isEditing.sync="isEditing"
      :isLoadingSds="isLoadingSds"
      :statusList="statusList"
      :showSdsDetailView.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :statusId.sync="sdsDetailItem.status_id"
      :publishedAt.sync="sdsDetailItem.published_at"
      :revisedAt.sync="sdsDetailItem.revised_at"
      :createdAt="sdsDetailItem.created_at"
      :updatedAt="sdsDetailItem.updated_at"
      :supplierConfirmedAt="sdsDetailItem.supplier_confirmed_at"
      :assessedAt.sync="sdsDetailItem.assessed_at"
      :supplierConfirmedAt="sdsDetailItem.supplier_confirmed_at"
      :name.sync="sdsDetailItem.name"
      :check="sdsDetailItem.check"
      :products.sync="sdsDetailItem.sds_products"
      :note.sync="sdsDetailItem.note"
      :adminNote.sync="sdsDetailItem.admin_note"
      :unNumber.sync="sdsDetailItem.sds_section14.un_number"
      :hasPrevSds="hasPrevSds"
      :hasNextSds="hasNextSds"
      :productFormItems.sync="productFormItems"
      :materialFormItems="[]"
      :casFormItems="[]"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @deleteCompanySds="deleteSds(sdsDetailItem.uuid)"
      @cancelEdit="fetchCompanySds(sdsDetailItem.uuid)"
    />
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

import { Sds } from '@/interfaces/model/general/sds';
import { StatusId } from '@/lib/enum';
import { pdfDisplayOptions, statusList } from '@/lib/formItem';
import { store } from '@/store/index';
import {
  dispatchDeleteCompanySdses,
  dispatchGetCompanySds,
  dispatchGetCompanySdsPdf,
  dispatchGetCompanySdses,
  dispatchGetCompanySdsesCount,
  dispatchUpdateCompanySds,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import { commitSetCompany } from '@/store/main/mutations';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import CompanySdsTable from '@/views/components/views/dashboard/CompanySdsTableCannotAnalysis.vue';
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
  setup(props) {
    const allSdsCheck = ref<boolean>(false);
    const showSdsDetailView = ref<boolean>(false);
    const selectedPdfDisplayOption = ref<string>('none');
    const pdfBlob = ref<string>('');
    const pdfName = ref<string>('');
    const companyFiles = ref<CompanySds[]>([]);
    const keywordList = ref<string[]>([]);
    const total = ref<number>(0);
    const page = ref<number>(1);
    const limit = ref<number>(50);
    const productFormItems = ref<Array<{ text: string; value: number }>>([]);
    const currentIndex = ref(0);
    const isLoadingSdses = ref<boolean>(false);
    const isLoadingSds = ref<boolean>(false);
    const isEditing = ref<boolean>(false);
    const activeSds = ref<Sds>();

    watch(allSdsCheck, (next, prev) => {
      companyFiles.value.forEach((row) => (row.check = next));
    });

    watch(selectedPdfDisplayOption, (next, prev) => {
      if (next === 'none') {
        activeSds.value = undefined;
      }
    });

    const selectedSdses = computed(() => {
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
      return currentIndex.value < companyFiles.value.length - 1;
    });

    const showPrevSds = async (): Promise<void> => {
      const index = currentIndex.value - 1;

      showSdsDetail(companyFiles.value[index], index);
    };

    const showNextSds = async (): Promise<void> => {
      const index = currentIndex.value + 1;

      showSdsDetail(companyFiles.value[index], index);
    };

    const showSdsDetail = async (item: any, index: number): Promise<void> => {
      // 一旦ビューを出す
      showSdsDetailView.value = true;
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

    const showPdf = async (item): Promise<void> => {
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

      const res = await dispatchGetCompanySdses(store, {
        companyId: store.state.main.company.uuid,
        limit: limit.value,
        page: page.value - 1,
        keywordList: keywordList.value,
        statusIdList: [StatusId.ERROR.value],
        sortState: null,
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
        hasSection14: false,
        hasSection15: false,
        hasAssistantLogCannotAnalysis: true,
      });
      if (res) {
        companyFiles.value.splice(0);
        companyFiles.value.push(
          ...res.data.sdses.map((x) => {
            return { ...x, check: false };
          })
        );
      }
    };

    const fetchCompanySdsesCountWithCondition = async (): Promise<void> => {
      isLoadingSdses.value = true;

      const res = await dispatchGetCompanySdsesCount(store, {
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
        statusIdList: [StatusId.ERROR.value],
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
      activeSds,
      selectedSdses,
    };
  },
});
</script>
