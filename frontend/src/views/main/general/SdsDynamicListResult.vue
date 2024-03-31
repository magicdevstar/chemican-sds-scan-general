<template>
  <div>
    <v-main class="d-flex flex-row fill-height pt-0">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row align-start mb-3">
          <router-link :to="{ name: 'sdsDynamicList' }"
            ><div class="font-bold primary--text">
              &lt; 一覧に戻る
            </div></router-link
          >
          <v-spacer></v-spacer>
        </div>
        <div class="align-start mt-5">
          <h2 class="font-bold" style="font-size: 20px">
            {{ dynamicList.name }}
          </h2>
          <div class="d-flex flex-row align-start mt-2">
            <div class="mr-2">
              最終更新日：{{ formatToDate(dynamicList.updated_at) }}
            </div>
            <div class="ml-2">作成者：ケミカン運営</div>
          </div>
        </div>
        <div
          class="mt-8 description-text"
          style="
            background-color: white;
            border-radius: 3px;
            color: #6c6c6c;
            padding: 15px;
          "
        >
          {{ dynamicList.description }}
        </div>
        <div class="text-left mt-5 text-subtitle-2">
          <v-icon color="info">mdi-information</v-icon>
          リストチェック完了：{{ lastCount }}/{{
            uploadedTotal
          }}、次回更新日時：{{ nextUpdateDate() }}
          <ul class="checklist-info">
            <li>
              登録されているSDS総数のうち、データ化が完了しているSDS数がチェックの対象となります。
            </li>
            <li>チェックは1日1回、深夜に行われます。</li>
          </ul>
        </div>
        <div class="d-flex flex-row mt-8">
          <div class="mr-2 text-center">
            対象SDS
            <div class="font-bold" style="color: #0f8277; font-size: 30px">
              {{ dynamicList.total }}
            </div>
          </div>
          <v-spacer></v-spacer>
          <div class="d-flex flex-row align-end fill-height">
            <v-btn
              :disabled="!hasPermission(P.CHECK_LIST_EXPORT)"
              @click="exportDynamicListResults"
              class="ml-5 custom-form-item"
              outlined
            >
              一括エクスポート
            </v-btn>
          </div>
        </div>
        <div class="d-flex flex-row fill-height">
          <div
            class="sds-list-table mr-2"
            v-bind:class="{
              'col-12': selectedPdfDisplayOption === 'none',
              'col-6': selectedPdfDisplayOption === 'default',
              'col-8': selectedPdfDisplayOption === 'min',
              'col-5': selectedPdfDisplayOption === 'max',
            }"
          >
            <DynamicListResultTable
              class="mt-2"
              :itemsPerPage.sync="limit"
              :page.sync="page"
              :total="total"
              :safetyDataSheets.sync="companyFiles"
              :isLoading="isLoadingSdses"
              :active-sds="activeSds"
              @showSdsDetail="showSdsDetail"
              @showPdf="showPdf"
              @fetchItems="fetchDynamicListResults"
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
    </v-main>
    <SdsTableDrawer
      v-if="showSdsDetailView"
      :isEditing.sync="isEditing"
      :isLoadingSds="isLoadingSds"
      :statusList="statusList"
      :showSdsDetailView.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :uuid="sds.uuid"
      :statusId.sync="sds.status_id"
      :publishedAt.sync="sds.published_at"
      :revisedAt.sync="sds.revised_at"
      :createdAt="sds.created_at"
      :updatedAt="sds.updated_at"
      :name.sync="sds.name"
      :check="sds.check"
      :products.sync="sds.sds_products"
      :note.sync="sds.note"
      :adminNote="sds.admin_note"
      :sdsSection8List.sync="sds.sds_section8_list"
      :unNumber.sync="sds.sds_section14.un_number"
      :hasPrevSds="hasPrevSds"
      :hasNextSds="hasNextSds"
      :productFormItems.sync="productFormItems"
      :materialFormItems.sync="materialFormItems"
      :casFormItems.sync="casFormItems"
      :canExportCreateSimpleCount.sync="canExportCreateSimpleCount"
      :canExportCreateSimpleCountV3.sync="canExportCreateSimpleCountV3"
      :dynamicLists="dynamicLists"
      :dynamicListResult="sds.dynamic_list_result"
      :assistantLogCrossChecks="sds.assistant_log_cross_checks"
      :fileTags="sds.tags"
      :tags="tags"
      :departments="sds.departments"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanyTag="doUpdateCompanyTag(sds.uuid, sds.tags)"
      @updateCompanySds="doUpdateCompanySds(sds.uuid, sds)"
      @deleteCompanySds="doDeleteCompanySds(sds.uuid)"
      @cancelEdit="cancelEdit(sds.uuid)"
      @exportCreateSimple="exportCreateSimple(sds.uuid)"
      @exportCreateSimpleV3="exportCreateSimpleV3(sds.uuid)"
      @openReanalysisSdsModal="openReanalysisSdsModal(sds.uuid)"
      @editDynamicListResult="editDynamicListResult"
      @addDynamicListResult="addDynamicListResult"
      @deleteDynamicListResult="deleteDynamicListResult"
    />
    <DownloadProgress
      :dialogShow="dialogShow"
      @cancelExportCreateSimple="cancelExportCreateSimple"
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

import { DynamicList } from '@/interfaces/api/general/dynamicList';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { FormItem } from '@/interfaces/lib/model';
import { Sds, SdsDynamicListResult } from '@/interfaces/model/general/sds';
import { MAX_LIMIT } from '@/lib/constant';
import { NewDynamicList } from '@/lib/constructor/model/general/dynamicList';
import { StatusId } from '@/lib/enum';
import { pdfDisplayOptions, statusList } from '@/lib/formItem';
import { formatToDate, removeLastPdfExtension } from '@/lib/formatter';
import router from '@/router';
import { store } from '@/store/index';
import { readDepartments } from '@/store/main/getters';
import {
  dispatchCancelCreateSimpleExportRequest,
  dispatchCreateReanalysisSds,
  dispatchDeleteDynamicListResult,
  dispatchGetCompanySdsesCount,
  dispatchGetDynamicList,
  dispatchGetDynamicListResults,
  dispatchGetDynamicLists,
  dispatchGetExportCreateSimple,
  dispatchGetExportCreateSimpleV3,
  dispatchGetExportDynamicListResults,
  dispatchPostDynamicListResult,
  dispatchPutDynamicListResult,
} from '@/store/main/actionsMain';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import CompanySdsTable from '@/views/components/views/dashboard/CompanySdsTable.vue';
import DynamicListResultTable from '@/views/components/views/dashboard/DynamicListResultTable.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsSearchForm from '@/views/components/views/dashboard/SdsSearchForm.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';
import {
  SdsTable,
  useSdsComposable,
} from '@/views/composables/main/general/useSds';

import { casNumberPattern } from '@/lib/regex';
import DownloadProgress from '@/views/components/views/dashboard/DownloadProgress.vue';
import { TagResponse } from '@/interfaces/model/general/tag';
import { useTagComposable } from '@/views/composables/main/general/useTag';
import { useDepartmentComposable } from '@/views/composables/main/general/useDepartment';


export default defineComponent({
  components: {
    BottomSheet,
    CompanySdsTable,
    SdsTableDrawer,
    SdsSearchForm,
    PdfViewer,
    dispatchGetDynamicList,
    dispatchGetCompanySdsesCount,
    DynamicListResultTable,
    formatToDate,
    DownloadProgress,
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
    const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

    const nextUpdateDate = () => {
      const japanNow = new Date(
        new Date().toLocaleString('en-US', { timeZone: 'Asia/Tokyo' })
      );

      japanNow.setDate(japanNow.getDate() + 1);
      japanNow.setHours(0, 30, 0, 0);

      const nextUpdateTime = new Date(
        japanNow.toLocaleString('en-US', {
          timeZone: Intl.DateTimeFormat().resolvedOptions().timeZone,
        })
      );

      const year = nextUpdateTime.getFullYear();
      const month = nextUpdateTime.getMonth() + 1;
      const date = nextUpdateTime.getDate();
      const hours = nextUpdateTime.getHours();
      const minutes = nextUpdateTime.getMinutes();

      return `${year}年${month}月${date}日${hours}時${minutes}分`;
    };
    const allSdsCheck = ref<boolean>(false);
    const showSdsDetailView = ref<boolean>(false);
    const selectedPdfDisplayOption = ref<string>('none');
    const pdfName = ref<string>('');
    const keywordList = ref<Array<string>>([]);
    const productFormItems = ref<Array<{ text: string; value: number }>>([]);
    const materialFormItems = ref<Array<FormItem>>([]);
    const casFormItems = ref<Array<FormItem>>([]);
    const page = ref<number>(1);
    const limit = ref<number>(50);
    const isLoadingSdses = ref<boolean>(false);
    const isLoadingSds = ref<boolean>(false);
    const isEditing = ref<boolean>(false);
    const statusIdList = ref<Array<number>>([...StatusId.values()]);
    const dynamicList = ref<DynamicList>({ ...NewDynamicList });
    const uploadedTotal = ref<number>(0);
    const lastCount = ref<number>(0);
    const companyFiles = ref<Sds[]>([]);
    const canExportCreateSimpleCount = ref<number>(0);
    const canExportCreateSimpleCountV3 = ref<number>(0);
    const dialogShow = ref<boolean>(false);
    const reanalysisSdsModalShow = ref<boolean>(false);
    const reanalysisSdsComment = ref<{
      comment: string;
      sds_id: string;
    }>({
      comment: '',
      sds_id: '',
    });
    const dynamicLists = ref<Array<DynamicList>>([]);
    const activeSds = ref<Sds>();
    const departments = computed(() => readDepartments(store));
    const {
      sds,
      sdses,
      total,
      pdfBlob,
      fetchCompanyUploadUsers,
      fetchCompanySds,
      fetchCompanySdses,
      fetchSdsPdf,
      fetchCompanySdsesCount,
      fetchCompanySdsesCountWithCondition,
      updateCompanySds,
      updateCompanyTag,
      deleteCompanySdses,
    } = useSdsComposable();
    const { getCompanyDepartments } = useDepartmentComposable();

    const { tags, getCompanyTag } = useTagComposable();

    const uploadingToCompletedStatusIdList = ref<Array<number>>([
      ...StatusId.uploadingToCompletedValues(),
    ]);

    const cancelExportCreateSimple = (): void => {
      dispatchCancelCreateSimpleExportRequest(store);
      dialogShow.value = false;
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

      await doFetchCompanySdses();
      await doFetchCompanySdsesCount();
      await doFetchCompanySdsesCountWithCondition();

      await doFetchCompanySds(reanalysisSdsComment.value.sds_id);
    };

    watch(allSdsCheck, (next, prev) => {
      sdses.value.forEach((row) => (row.check = next));
    });

    watch(showSdsDetailView, (next, prev) => {
      if (next === false) {
        activeSds.value = undefined;
      }
    });

    const sdsSelectedBottomSheetCheckedSum = computed((): number => {
      return sdses.value.filter((row) => row.check === true).length;
    });

    const currentIndex = ref(0);
    const hasPrevSds = computed((): boolean => {
      return currentIndex.value > 0;
    });

    const hasNextSds = computed((): boolean => {
      return currentIndex.value < sdses.value.length - 1;
    });

    const showPrevSds = async (): Promise<void> => {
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

    const resetSearchForm = (): void => {
      keywordList.value = [];
    };

    const showSdsDetail = async (item: any, index: number): Promise<void> => {
      // 一旦ビューを出す
      showSdsDetailView.value = true;
      isLoadingSds.value = true;
      canExportCreateSimpleCount.value = 0;
      canExportCreateSimpleCountV3.value = 0;

      activeSds.value = item;
      await doFetchCompanySds(item.uuid);
      await doFetchPdf(item.uuid);

      selectedPdfDisplayOption.value = 'none';
      currentIndex.value = index;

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

      isLoadingSds.value = false;
    };

    const showPdf = async (item): Promise<void> => {
      await doFetchPdf(item.uuid);

      selectedPdfDisplayOption.value = 'max';
      showSdsDetailView.value = false;
      pdfName.value = item.name;
    };

    const pdpageScalefApp = computed((): string => {
      return selectedPdfDisplayOption.value == 'max'
        ? 'page-width'
        : 'page-fit';
    });

    const doFetchPdf = async (sdsId: string): Promise<void> => {
      fetchSdsPdf({
        companyId: store.state.main.company.uuid,
        sdsId: sdsId,
      });
    };

    const doFetchCompanySds = async (sdsId: string): Promise<void> => {
      const res = await fetchCompanySds({
        sdsId: sdsId,
        companyId: store.state.main.company.uuid,
      });
    };

    const doFetchCompanyUploadUsers = async (): Promise<void> => {
      //fetch users from the same company with the current user
      const res = await fetchCompanyUploadUsers({
        companyId: store.state.main.company.uuid,
      });
    };

    const doFetchCompanySdses = async (): Promise<void> => {
      isLoadingSdses.value = true;

      const res = await fetchCompanySdses({
        limit: limit.value,
        page: page.value - 1,
        keywordList: keywordList.value,
        companyId: store.state.main.company.uuid,
        statusIdList: statusIdList.value,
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
        hasAssistantLogCannotAnalysis: false,
      });

      isLoadingSdses.value = false;
    };

    const doFetchCompanySdsesCountWithCondition = async (): Promise<void> => {
      isLoadingSdses.value = true;

      const res = await fetchCompanySdsesCountWithCondition({
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
        statusIdList: statusIdList.value,
      });

      isLoadingSdses.value = false;
    };

    const doFetchCompanySdsesCount = async (): Promise<void> => {
      isLoadingSdses.value = true;

      const res = await fetchCompanySdsesCount({
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
      });

      isLoadingSdses.value = false;
    };

    const doDeleteCompanySds = async (sdsId: string): Promise<void> => {
      await deleteCompanySdses({
        companyId: store.state.main.company.uuid,
        form: {
          sds_uuid_list: [sdsId],
        },
      });
      await doFetchCompanySdses();
      await doFetchCompanySdsesCount();
      await doFetchCompanySdsesCountWithCondition();
    };

    const doDeleteCompanySdses = async (): Promise<void> => {
      const checkedFileList = sdses.value.filter((row) => row.check === true);

      const res = await deleteCompanySdses({
        companyId: store.state.main.company.uuid,
        form: {
          sds_uuid_list: checkedFileList.map((x) => x.uuid),
        },
      });
      await doFetchCompanySdses();
      await doFetchCompanySdsesCount();
      await doFetchCompanySdsesCountWithCondition();
    };

    const doUpdateCompanyTag = async (
      sdsId: string,
      data: Array<TagResponse>
    ): Promise<void> => {
      console.log('sdsId --->', sdsId, '\ndata --->', data);
      await updateCompanyTag({
        companyId: store.state.main.company.uuid,
        sdsId: sdsId,
        tags: data,
      });
    };

    const doUpdateCompanySds = async (
      sdsId: string,
      data: SdsTable
    ): Promise<void> => {
      const res = await updateCompanySds(store.state.main.company.uuid, sdsId, {
        name: data.name,
        note: data.note,
        status_id: data.status_id,
        published_at: data.published_at,
        revised_at: data.revised_at,
        updated_by: store.state.main.userProfile.uuid,
        deleted_at: data.deleted_at,
        sds_section14: {
          id: data.sds_section14.id,
          sds_id: data.sds_section14.sds_id,
          un_number: data.sds_section14.un_number,
          deleted_at: data.sds_section14.deleted_at,
        },
        sds_section8_list: data.sds_section8_list.map((section8) => {
          return {
            id: section8.id,
            sds_id: section8.sds_id,
            skin_protection: section8.skin_protection,
            deleted_at: section8.deleted_at,
          };
        }),
        products: data.sds_products.map((x) => {
          return {
            id: x.id,
            sds_id: x.sds_id,
            name: x.name,
            deleted_at: x.deleted_at,
            sds_section1_importers: x.sds_section1_importers.map((im) => {
              return {
                id: im.id,
                sds_id: im.sds_id,
                sds_product_id: im.sds_product_id,
                name: im.name,
                phone: im.phone,
                address: im.address,
                email: im.email,
                deleted_at: im.deleted_at,
              };
            }),
            sds_section1_manufacturers: x.sds_section1_manufacturers.map(
              (im) => {
                return {
                  id: im.id,
                  sds_id: im.sds_id,
                  sds_product_id: im.sds_product_id,
                  name: im.name,
                  phone: im.phone,
                  address: im.address,
                  email: im.email,
                  deleted_at: im.deleted_at,
                };
              }
            ),
            sds_section2_list: x.sds_section2_list.map((x) => {
              return {
                id: x.id,
                sds_id: x.sds_id,
                sds_product_id: x.sds_product_id,
                item_id: x.item_id,
                category_id: x.category_id,
                deleted_at: x.deleted_at,
                sds_section2_hazard_list: x.sds_section2_hazard_list.map(
                  (y) => {
                    return {
                      id: y.id,
                      sds_id: y.sds_id,
                      sds_section2_id: y.sds_section2_id,
                      hazard_id: y.hazard_id,
                      deleted_at: y.deleted_at,
                    };
                  }
                ),
              };
            }),
            sds_section2_label: {
              id: x.sds_section2_label.id,
              sds_id: x.sds_section2_label.sds_id,
              sds_product_id: x.sds_section2_label.sds_product_id,
              bomb: x.sds_section2_label.bomb,
              fire: x.sds_section2_label.fire,
              fire_circle: x.sds_section2_label.fire_circle,
              gas: x.sds_section2_label.gas,
              corrosion: x.sds_section2_label.corrosion,
              toxic: x.sds_section2_label.toxic,
              exclamation: x.sds_section2_label.exclamation,
              health: x.sds_section2_label.health,
              environment: x.sds_section2_label.environment,
              signal_words: x.sds_section2_label.signal_words,
              deleted_at: x.sds_section2_label.deleted_at,
            },
            sds_section3: {
              id: x.sds_section3.id,
              sds_id: x.sds_section3.sds_id,
              sds_product_id: x.sds_section3.sds_product_id,
              composition_id: x.sds_section3.composition_id,
              deleted_at: x.sds_section3.deleted_at,
              material_list: x.sds_section3.material_list.map((s3) => {
                return {
                  id: s3.id,
                  sds_id: s3.sds_id,
                  sds_section3_id: s3.sds_section3_id,
                  material_name: s3.material_name,
                  concentration: s3.concentration,
                  concentration_inequality_sign:
                    s3.concentration_inequality_sign,
                  concentration_unit: s3.concentration_unit,
                  concentration_min: s3.concentration_min,
                  concentration_max: s3.concentration_max,
                  encs_number: s3.encs_number,
                  ishl_number: s3.ishl_number,
                  deleted_at: s3.deleted_at,
                  cas_list: s3.cas_list.map((cas) => {
                    return {
                      id: s3.id,
                      sds_id: s3.sds_id,
                      sds_section3_material_id: cas.sds_section3_material_id,
                      cas_number: cas.cas_number,
                      deleted_at: cas.deleted_at,
                    };
                  }),
                };
              }),
            },
            sds_section8_acgih_list: x.sds_section8_acgih_list.map(
              (section8) => {
                return {
                  id: section8.id,
                  sds_id: section8.sds_id,
                  sds_product_id: section8.sds_product_id,
                  category_id: section8.category_id,
                  concentration: section8.concentration,
                  concentration_unit: section8.concentration_unit,
                  concentration_note: section8.concentration_note,
                  amount: section8.amount,
                  amount_unit: section8.amount_unit,
                  amount_note: section8.amount_note,
                  other: section8.other,
                  deleted_at: section8.deleted_at,
                  material_list: section8.material_list.map((material) => {
                    return {
                      id: material.id,
                      sds_id: material.sds_id,
                      sds_section8_acgih_id: material.sds_section8_acgih_id,
                      material_name: material.material_name,
                      deleted_at: material.deleted_at,
                      cas_list: material.cas_list.map((cas) => {
                        return {
                          id: cas.id,
                          sds_id: cas.sds_id,
                          sds_section8_acgih_material_id:
                            cas.sds_section8_acgih_material_id,
                          cas_number: cas.cas_number,
                          deleted_at: cas.deleted_at,
                        };
                      }),
                    };
                  }),
                };
              }
            ),
            sds_section8_jsoh_list: x.sds_section8_jsoh_list.map((section8) => {
              return {
                id: section8.id,
                sds_id: section8.sds_id,
                sds_product_id: section8.sds_product_id,
                category_concentration_id: section8.category_concentration_id,
                category_dust_id: section8.category_dust_id,
                category_dust_respirable_id:
                  section8.category_dust_respirable_id,
                concentration: section8.concentration,
                concentration_unit: section8.concentration_unit,
                concentration_note: section8.concentration_note,
                amount: section8.amount,
                amount_unit: section8.amount_unit,
                amount_note: section8.amount_note,
                other: section8.other,
                deleted_at: section8.deleted_at,
                material_list: section8.material_list.map((material) => {
                  return {
                    id: material.id,
                    sds_id: material.sds_id,
                    sds_section8_jsoh_id: material.sds_section8_jsoh_id,
                    material_name: material.material_name,
                    deleted_at: material.deleted_at,
                    cas_list: material.cas_list.map((cas) => {
                      return {
                        id: cas.id,
                        sds_id: cas.sds_id,
                        sds_section8_jsoh_material_id:
                          cas.sds_section8_jsoh_material_id,
                        cas_number: cas.cas_number,
                        deleted_at: cas.deleted_at,
                      };
                    }),
                  };
                }),
              };
            }),
            sds_section8_dnel_dmel_list: x.sds_section8_dnel_dmel_list.map(
              (section8) => {
                return {
                  id: section8.id,
                  sds_id: section8.sds_id,
                  sds_product_id: section8.sds_product_id,
                  category_user_id: section8.category_user_id,
                  category_term_id: section8.category_term_id,
                  category_dust_route_id: section8.category_dust_route_id,
                  category_measurement_id: section8.category_measurement_id,
                  concentration: section8.concentration,
                  concentration_unit: section8.concentration_unit,
                  concentration_note: section8.concentration_note,
                  amount: section8.amount,
                  amount_unit: section8.amount_unit,
                  amount_note: section8.amount_note,
                  other: section8.other,
                  deleted_at: section8.deleted_at,
                  material_list: section8.material_list.map((material) => {
                    return {
                      id: material.id,
                      sds_id: material.sds_id,
                      sds_section8_dnel_dmel_id:
                        material.sds_section8_dnel_dmel_id,
                      material_name: material.material_name,
                      deleted_at: material.deleted_at,
                      cas_list: material.cas_list.map((cas) => {
                        return {
                          id: cas.id,
                          sds_id: cas.sds_id,
                          sds_section8_dnel_dmel_material_id:
                            cas.sds_section8_dnel_dmel_material_id,
                          cas_number: cas.cas_number,
                          deleted_at: cas.deleted_at,
                        };
                      }),
                    };
                  }),
                };
              }
            ),
            sds_section9_list: x.sds_section9_list.map((s9) => {
              return {
                id: s9.id,
                sds_id: x.sds_id,
                sds_product_id: s9.sds_product_id,
                condition: s9.condition,
                flash_point: s9.flash_point,
                physical_condition: s9.physical_condition,
                form: s9.form,
                measurement_method: s9.measurement_method,
                deleted_at: s9.deleted_at,
                flash_point_list: [],
                boiling_point_list: [],
              };
            }),
            sds_section9_flash_point_list: x.sds_section9_flash_point_list.map(
              (f) => {
                return {
                  id: f.id,
                  sds_id: f.sds_id,
                  sds_product_id: f.sds_product_id,
                  flash_point_min: f.flash_point_min,
                  flash_point_max: f.flash_point_max,
                  flash_point_inequality_sign: f.flash_point_inequality_sign,
                  flash_point_unit: f.flash_point_unit,
                  flash_point: f.flash_point,
                  measurement_method: f.measurement_method,
                  note: f.note,
                  created_at: f.created_at,
                  updated_at: f.updated_at,
                  deleted_at: f.deleted_at,
                };
              }
            ),
            sds_section9_boiling_point_list:
              x.sds_section9_boiling_point_list.map((f) => {
                return {
                  id: f.id,
                  sds_id: f.sds_id,
                  sds_product_id: f.sds_product_id,
                  boiling_point_min: f.boiling_point_min,
                  boiling_point_max: f.boiling_point_max,
                  boiling_point_inequality_sign:
                    f.boiling_point_inequality_sign,
                  boiling_point_unit: f.boiling_point_unit,
                  boiling_point: f.boiling_point,
                  measurement_method: f.measurement_method,
                  note: f.note,
                  created_at: f.created_at,
                  updated_at: f.updated_at,
                  deleted_at: f.deleted_at,
                };
              }),
            sds_section15_list: x.sds_section15_list.map((section15) => {
              return {
                id: section15.id,
                sds_id: section15.sds_id,
                sds_product_id: section15.sds_product_id,
                law_id: section15.law_id,
                regulation1_id: section15.regulation1_id,
                regulation2_id: section15.regulation2_id,
                regulation3_id: section15.regulation3_id,
                regulation4_id: section15.regulation4_id,
                regulation5_id: section15.regulation5_id,
                applicable: section15.applicable,
                text: section15.text,
                deleted_at: section15.deleted_at,
                material_list: section15.material_list.map((material) => {
                  return {
                    id: material.id,
                    sds_id: material.sds_id,
                    sds_section15_id: material.sds_section15_id,
                    material_name: material.material_name,
                    deleted_at: material.deleted_at,
                    cas_list: material.cas_list.map((cas) => {
                      return {
                        id: cas.id,
                        sds_id: cas.sds_id,
                        sds_section15_material_id:
                          cas.sds_section15_material_id,
                        cas_number: cas.cas_number,
                        deleted_at: cas.deleted_at,
                      };
                    }),
                  };
                }),
              };
            }),
          };
        }),
      });
      if (res) {
        await doFetchCompanySds(data.uuid);
        await doFetchCompanySdses();
        await doFetchCompanySdsesCount();
        await doFetchCompanySdsesCountWithCondition();
      }
    };

    const downloadExportData = (): void => {
      const params = new URLSearchParams(location.href.split('?')[1]);
      const isExport = params.get('export');

      if (!!isExport) {
        const link = document.createElement('a');
        const bucket = params.get('bucket');
        const companyId = params.get('companyId');
        const filename = params.get('filename');
        const query = {
          'X-Goog-Algorithm': params.get('X-Goog-Algorithm') ?? '',
          'X-Goog-Credential': params.get('X-Goog-Credential') ?? '',
          'X-Goog-Date': params.get('X-Goog-Date') ?? '',
          'X-Goog-Expires': params.get('X-Goog-Expires') ?? '',
          'X-Goog-SignedHeaders': params.get('X-Goog-SignedHeaders') ?? '',
          'X-Goog-Signature': params.get('X-Goog-Signature') ?? '',
        };
        const urlSearchParam = new URLSearchParams(query).toString();
        const url = `https://storage.googleapis.com/${bucket}/export/${companyId}/${filename}?${urlSearchParam}`;
        link.href = url;
        link.download = `SDS一覧.xlsx`;
        link.click();
      }
    };

    const cancelEdit = async (sdsId: string): Promise<void> => {
      isLoadingSds.value = true;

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

      isLoadingSds.value = false;
    };

    const confirmSave = (event): void => {
      if (isEditing.value) {
        event.preventDefault();
        event.returnValue = '編集中の作業は保存されませんが、よろしいですか？';
      }
    };

    const fetchCompanySdsesCountWithAll = async (): Promise<void> => {
      const res = await dispatchGetCompanySdsesCount(store, {
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
        statusIdList: uploadingToCompletedStatusIdList.value,
      });
      if (res) {
        uploadedTotal.value = res.data.total;
      }
    };

    const fetchDynamicList = async () => {
      const res = await dispatchGetDynamicList(store, {
        dynamicListId: Number(router.currentRoute.params.id),
      });
      if (res && res.data) {
        dynamicList.value = res.data;
        lastCount.value = res.data.last_count;
      }
    };

    const findDynamicListNote = (dynamicListId, dynamicListResult): string => {
      const note =
        dynamicListResult.find((x) => x.dynamic_list_id === dynamicListId)
          .note ?? '';
      return note;
    };

    const fetchDynamicListResults = async (): Promise<void> => {
      isLoadingSdses.value = true;
      companyFiles.value.splice(0);

      const res = await dispatchGetDynamicListResults(store, {
        dynamicListId: Number(router.currentRoute.params.id),
      });
      if (res) {
        total.value = res.data.total;
        companyFiles.value.splice(0);
        companyFiles.value.push(
          ...res.data.map((x) => {
            return {
              id: x.id,
              dynamic_list_id: x.dynamic_list_id,
              uuid: x.sds.uuid,
              name: x.sds.name,
              note: findDynamicListNote(
                x.dynamic_list_id,
                x.sds.dynamic_list_result
              ),
              cause: x.cause,
              created_user: x.sds.created_user,
              departments: x.sds.departments,
              sds_products: x.sds.sds_products,
              revised_at: x.sds.revised_at,
              created_at: x.created_at,
            };
          })
        );
      }

      isLoadingSdses.value = false;
    };

    const exportDynamicListResults = async (): Promise<void> => {
      const dynamicListId = Number(router.currentRoute.params.id);
      const res = await dispatchGetExportDynamicListResults(store, {
        dynamicListId: dynamicListId,
      });
      if (res) {
        const blob = new Blob([res.data], {
          type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        });
        const link = document.createElement('a');
        link.href = URL.createObjectURL(blob);
        link.download = `export_link_${dynamicListId}.xlsx`;
        document.body.appendChild(link);

        link.click();

        document.body.removeChild(link);
      }
    };

    const fetchDynamicLists = async () => {
      dynamicLists.value.splice(0);

      const res = await dispatchGetDynamicLists(store, {
        page: page.value - 1,
        limit: MAX_LIMIT,
      });
      if (res && res.data) {
        dynamicLists.value = [...res.data.items];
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

          const exportSds = companyFiles.value.find((x) => x.uuid === sdsId);
          if (exportSds) {
            const link = document.createElement('a');

            const fileName = removeLastPdfExtension(exportSds.name);
            const now = new Date();

            // 日本のタイムゾーンに変換
            const japanTime = new Intl.DateTimeFormat('ja-JP', {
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
            document.body.appendChild(link);

            link.click();

            document.body.removeChild(link);
          }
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

          const exportSds = companyFiles.value.find((x) => x.uuid === sdsId);
          if (exportSds) {
            const link = document.createElement('a');

            const fileName = removeLastPdfExtension(exportSds.name);
            const now = new Date();

            // 日本のタイムゾーンに変換
            const japanTime = new Intl.DateTimeFormat('ja-JP', {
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
            link.download = `${fileName}_${timestampString}_CREATE SIMPLE v3.0.zip`;
            document.body.appendChild(link);

            link.click();

            document.body.removeChild(link);
          }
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

    onMounted(async (): Promise<void> => {
      downloadExportData();
      window.onbeforeunload = confirmSave;
      await getCompanyTag();
      await doFetchCompanyUploadUsers();
      await getCompanyDepartments();

      if (router.currentRoute.query.uuid) {
        const name = router.currentRoute.query.name as string;
        keywordList.value.push(name);

        await fetchDynamicList();
        await fetchDynamicListResults();
        await fetchCompanySdsesCountWithAll();
        fetchDynamicLists();

        currentIndex.value = companyFiles.value.findIndex(
          (x) => x.uuid === router.currentRoute.query.uuid
        );
        const item = companyFiles.value.find(
          (x) => x.uuid === router.currentRoute.query.uuid
        );
        if (item) {
          showSdsDetail(item, companyFiles.value.indexOf(item));
        }
      } else {
        await fetchDynamicList();
        await fetchDynamicListResults();
        await fetchCompanySdsesCountWithAll();
        fetchDynamicLists();
      }
    });

    return {
      keywordList,
      pdfBlob,
      pdfName,
      limit,
      total,
      page,
      statusList,
      sdsSelectedBottomSheetCheckedSum,
      allSdsCheck,
      pdfDisplayOptions,
      sds,
      sdses,
      isLoadingSdses,
      isLoadingSds,
      isEditing,
      showSdsDetailView,
      pdpageScalefApp,
      productFormItems,
      materialFormItems,
      casFormItems,
      selectedPdfDisplayOption,
      showPrevSds,
      showNextSds,
      hasPrevSds,
      hasNextSds,
      showPdf,
      showSdsDetail,
      doDeleteCompanySds,
      doDeleteCompanySdses,
      doUpdateCompanySds,
      cancelEdit,
      resetPagenation,
      resetSearchForm,
      doFetchCompanySdses,
      doFetchCompanySdsesCount,
      doFetchCompanySdsesCountWithCondition,
      doFetchCompanySds,
      doFetchPdf,
      downloadExportData,
      fetchCompanySdsesCountWithAll,
      fetchDynamicList,
      fetchDynamicListResults,
      dynamicList,
      formatToDate,
      exportDynamicListResults,
      uploadedTotal,
      lastCount,
      companyFiles,
      nextUpdateDate,
      exportCreateSimple,
      exportCreateSimpleV3,
      dialogShow,
      cancelExportCreateSimple,
      canExportCreateSimpleCount,
      canExportCreateSimpleCountV3,
      reanalysisSdsModalShow,
      openReanalysisSdsModal,
      closeReanalysisSdsModal,
      reanalysisSds,
      reanalysisSdsComment,
      dynamicLists,
      fetchDynamicLists,
      editDynamicListResult,
      addDynamicListResult,
      deleteDynamicListResult,
      activeSds,
      hasPermission,
      doUpdateCompanyTag,
      doFetchCompanyUploadUsers,
      tags,
      departments,
      findDynamicListNote,
      StatusId,
      P
    };
  },
});
</script>
<style lang="scss" scoped>
.transparent-table {
  background: transparent !important;
  box-shadow: none !important;
  width: 100%;
}

.v-data-table__wrapper {
  overflow-x: auto;
}
.transparent-table td,
.transparent-table th {
  padding: 10px !important; // 上下のpaddingを調整
}
.font-bold {
  font-weight: 900;
}

.new-label {
  color: #fff;
  background-color: #0f8277;
  padding: 1px 5px;
  font-size: 0.7rem;
  margin-right: 5px;
  border-radius: 5px;
}
.description-text {
  white-space: pre-line;
}

ul.checklist-info {
  padding: 0;
  margin-top: 10px;
  margin-left: 45px;
}
.checklist-info li {
  font-size: 12px;
  list-style-type: disc;
}
</style>
