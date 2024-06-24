<template>
  <div>
    <v-main class="d-flex flex-row fill-height pt-0">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row align-start">
          <SdsSearchForm
            :keyword-list.sync="keywordList"
            :disabled="isLoadingSdses"
            @change="
              resetPagenation(),
                doFetchCompanySdses(),
                doFetchCompanySdsesCountWithCondition()
            "
          />

          <v-btn
            class="ml-5 custom-form-item"
            outlined
            :disabled="isLoadingSdses"
            @click="
              resetPagenation(),
                doFetchCompanySdses(),
                doFetchCompanySdsesCountWithCondition()
            "
          >
            検索する
          </v-btn>

          <v-btn
            outlined
            class="ml-5 custom-form-item"
            :disabled="isLoadingSdses"
            @click="toggleFilterPane"
          >
            <v-icon left>mdi-filter</v-icon>
            フィルター
          </v-btn>

          <v-spacer></v-spacer>
          <div class="d-flex justify-content-end">
            <v-btn
              depressed
              class="font-weight-bold"
              color="primary"
              :disabled="!hasPermission(P.SDS_EXPORT)"
              @click="openExportDialog"
            >
              エクスポート
            </v-btn>
            <ExportSdsDialog
              :is-open="isOpenExportDialog"
              :selected-sdses="selectedSdses"
              :is-exporting="isExporting"
              @closeDialog="closeExportDialog"
            ></ExportSdsDialog>
          </div>
        </div>

        <div class="py-2">
          <div class="d-flex flex-column justify-content-start">
            <span v-if="hasFilterCriteria" class="mr-2 mb-1 body-2"
              >現在の検索条件 :</span
            >
            <div class="d-flex align-center justify-content-start">
              <div>
                <div
                  v-if="filterCriteria.sdsName || filterCriteria.productName"
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <v-chip
                    v-if="filterCriteria.sdsName"
                    close
                    small
                    class="mr-2"
                    @click:close="removeSdsName()"
                  >
                    SDS名:
                    {{ filterCriteria.sdsName }}
                  </v-chip>
                  <v-chip
                    v-if="filterCriteria.productName"
                    close
                    small
                    class="mr-2"
                    @click:close="removeProductName()"
                  >
                    製品名:
                    {{ filterCriteria.productName }}
                  </v-chip>
                </div>
                <div
                  v-if="
                    filterCriteria.revisedAtStartDate ||
                    filterCriteria.revisedAtEndDate
                  "
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="mr-2 mb-1 body-2">SDS改訂日 :</span>
                  <v-chip
                    v-if="filterCriteria.revisedAtStartDate"
                    close
                    small
                    class="mr-2"
                    @click:close="removeRevisedAtStartDate()"
                  >
                    開始:
                    {{ filterCriteria.revisedAtStartDate }}
                  </v-chip>
                  <v-chip
                    v-if="filterCriteria.revisedAtEndDate"
                    close
                    small
                    class="mr-2"
                    @click:close="removeRevisedAtEndDate()"
                  >
                    終了:
                    {{ filterCriteria.revisedAtEndDate }}
                  </v-chip>
                </div>
                <div
                  v-if="
                    filterCriteria.createdAtStartDate ||
                    filterCriteria.createdAtEndDate
                  "
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="mr-2 mb-1 body-2">PDFアップロード日 :</span>
                  <v-chip
                    v-if="filterCriteria.createdAtStartDate"
                    close
                    small
                    class="mr-2"
                    @click:close="removeCreatedAtStartDate()"
                  >
                    開始:
                    {{ filterCriteria.createdAtStartDate }}
                  </v-chip>
                  <v-chip
                    v-if="filterCriteria.createdAtEndDate"
                    close
                    small
                    class="mr-2"
                    @click:close="removeCreatedAtEndDate()"
                  >
                    終了:
                    {{ filterCriteria.createdAtEndDate }}
                  </v-chip>
                </div>
                <div
                  v-if="filterCriteria.statusGroupId.length"
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="body-2">ステータス : </span>&nbsp;&nbsp;
                  <v-chip
                    v-for="(statusId, index) in filterCriteria.statusGroupId"
                    :key="`status-${index}`"
                    close
                    small
                    class="mr-2"
                    @click:close="removeStatusGroupId(statusId)"
                  >
                    {{ statusId }}
                  </v-chip>
                </div>
                <div
                  v-if="filterCriteria.uploadUsers.length"
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="body-2">アップロードユーザー : </span
                  >&nbsp;&nbsp;
                  <v-chip
                    v-for="(userId, index) in filterCriteria.uploadUsers"
                    :key="`user-${index}`"
                    close
                    small
                    class="mr-2"
                    @click:close="removeUploadUserId(userId)"
                  >
                    {{ getFullName(userId) }}
                  </v-chip>
                </div>
                <div
                  v-if="filterCriteria.tags.length"
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="body-2">タグ : </span>&nbsp;&nbsp;
                  <v-chip
                    v-for="(tag, index) in filterCriteria.tags"
                    :key="index"
                    close
                    small
                    class="mr-2"
                    @click:close="removeTagsId(tag.id)"
                  >
                    {{ tag.name }}
                  </v-chip>
                </div>
                <div
                  v-if="filterCriteria.departments.length"
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="body-2">部署 : </span>&nbsp;&nbsp;
                  <v-chip
                    v-for="department in filterCriteria.departments"
                    :key="department.uuid"
                    close
                    small
                    class="mr-2"
                    @click:close="removeDepartmentId(department.uuid)"
                  >
                    {{ department.name }}
                  </v-chip>
                </div>
              </div>

              <v-spacer></v-spacer>

              <v-btn
                v-if="hasFilterCriteria"
                text
                :disabled="isLoadingSdses"
                class="text-decoration-underline"
                @click="resetFilters()"
              >
                フィルターをクリアする
              </v-btn>
            </div>
          </div>
        </div>

        <div>
          <v-expand-transition>
            <div v-if="isFilterPanelVisible" class="filter-pane">
              <v-sheet class="pa-5" rounded="lg">
                <v-card-title class="d-flex justify-start">
                  <span class="py-1 rounded accent-font"
                    ><v-icon>mdi-filter</v-icon> フィルター</span
                  >
                </v-card-title>
                <v-card-text>
                  <v-row>
                    <v-col cols="3" class="p-2">
                      <span class="subtitle-2">SDS名</span>
                      <v-text-field
                        v-model="tempfilterCriteria.sdsName"
                        class="pt-2 pb-2"
                        type="plain"
                        outlined
                        dense
                      ></v-text-field>
                    </v-col>
                    <v-col cols="3" class="p-2">
                      <span class="subtitle-2">製品名</span>
                      <v-text-field
                        v-model="tempfilterCriteria.productName"
                        class="pt-2 pb-2"
                        type="plain"
                        outlined
                        dense
                      ></v-text-field>
                    </v-col>
                    <v-col cols="3" class="p-2">
                      <span class="subtitle-2">SDS改訂日</span>
                      <div class="d-flex pt-2 pb-2" style="height: 48px">
                        <span class="subtitle-2 pt-1">開始</span>
                        <v-dialog
                          ref="dialog"
                          v-model="isDialogVisibleRevisedAtStartDate"
                          width="290px"
                        >
                          <template #activator="{ on, attrs }">
                            <v-text-field
                              v-model="tempfilterCriteria.revisedAtStartDate"
                              append-icon="mdi-calendar"
                              v-bind="attrs"
                              outlined
                              dense
                              clearable
                              readonly
                              class="ml-2 h-10"
                              v-on="on"
                              @change="saveDate(1)"
                            ></v-text-field>
                          </template>
                          <v-date-picker
                            v-model="tempfilterCriteria.revisedAtStartDate"
                            no-title
                            dense
                            locale="ja-jp"
                            :max="tempfilterCriteria.revisedAtEndDate"
                          >
                            <v-spacer></v-spacer>
                            <v-btn text color="primary" @click="saveDate(1)"
                              >OK</v-btn
                            >
                          </v-date-picker>
                        </v-dialog>
                      </div>
                      <div class="d-flex pt-2 pb-2">
                        <span class="subtitle-2 pt-1">終了</span>
                        <v-dialog
                          ref="dialog"
                          v-model="isDialogVisibleRevisedAtEndDate"
                          width="290px"
                        >
                          <template #activator="{ on, attrs }">
                            <v-text-field
                              v-model="tempfilterCriteria.revisedAtEndDate"
                              append-icon="mdi-calendar"
                              v-bind="attrs"
                              outlined
                              dense
                              clearable
                              readonly
                              class="ml-2 h-10"
                              v-on="on"
                              @change="saveDate(2)"
                            ></v-text-field>
                          </template>
                          <v-date-picker
                            v-model="tempfilterCriteria.revisedAtEndDate"
                            no-title
                            dense
                            locale="ja-jp"
                            :min="tempfilterCriteria.revisedAtStartDate"
                          >
                            <v-spacer></v-spacer>
                            <v-btn text color="primary" @click="saveDate(2)"
                              >OK</v-btn
                            >
                          </v-date-picker>
                        </v-dialog>
                      </div>
                    </v-col>
                    <v-col cols="3" class="p-2">
                      <span class="subtitle-2">PDFアップロード日</span>
                      <div class="d-flex pt-2 pb-2" style="height: 48px">
                        <span class="subtitle-2 pt-1">開始</span>
                        <v-dialog
                          ref="dialog1"
                          v-model="isDialogVisibleCreatedAtStartDate"
                          width="290px"
                        >
                          <template #activator="{ on, attrs }">
                            <v-text-field
                              v-model="tempfilterCriteria.createdAtStartDate"
                              append-icon="mdi-calendar"
                              readonly
                              v-bind="attrs"
                              outlined
                              dense
                              clearable
                              class="ml-2 h-10"
                              v-on="on"
                              @change="saveDate(3)"
                            ></v-text-field>
                          </template>
                          <v-date-picker
                            v-model="tempfilterCriteria.createdAtStartDate"
                            no-title
                            dense
                            locale="ja-jp"
                            :max="tempfilterCriteria.createdAtEndDate"
                          >
                            <v-spacer></v-spacer>
                            <v-btn text color="primary" @click="saveDate(3)"
                              >OK</v-btn
                            >
                          </v-date-picker>
                        </v-dialog>
                      </div>
                      <div class="d-flex pt-2 pb-2" style="height: 48px">
                        <span class="subtitle-2 pt-1">終了</span>
                        <v-dialog
                          ref="dialog1"
                          v-model="isDialogVisibleCreatedAtEndDate"
                          width="290px"
                        >
                          <template #activator="{ on, attrs }">
                            <v-text-field
                              v-model="tempfilterCriteria.createdAtEndDate"
                              append-icon="mdi-calendar"
                              readonly
                              v-bind="attrs"
                              outlined
                              dense
                              clearable
                              class="ml-2 h-10"
                              v-on="on"
                              @change="saveDate(4)"
                            ></v-text-field>
                          </template>
                          <v-date-picker
                            v-model="tempfilterCriteria.createdAtEndDate"
                            no-title
                            dense
                            locale="ja-jp"
                            :min="tempfilterCriteria.createdAtStartDate"
                          >
                            <v-spacer></v-spacer>
                            <v-btn text color="primary" @click="saveDate(4)"
                              >OK</v-btn
                            >
                          </v-date-picker>
                        </v-dialog>
                      </div>
                    </v-col>
                  </v-row>
                  <v-row>
                    <v-col cols="3">
                      <span class="subtitle-2"> ステータス</span>
                      <v-select
                        v-model="tempfilterCriteria.statusGroupId"
                        :items="statusTextList"
                        label="選択してください"
                        multiple
                      >
                      </v-select>
                    </v-col>
                    <v-col cols="3">
                      <span class="subtitle-2"> アップロードユーザー</span>
                      <v-select
                        v-model="tempfilterCriteria.uploadUsers"
                        :items="filteredUsers"
                        item-value="uuid"
                        item-text="full_name"
                        label="選択してください"
                        multiple
                        hide-details
                      >
                        <template #prepend-item>
                          <v-text-field
                            v-model="searchUserText"
                            prepend-inner-icon="mdi-magnify"
                            outlined
                            hide-details
                            class="mr-2 ml-2"
                            dense
                          ></v-text-field>
                        </template>
                      </v-select>
                    </v-col>
                    <v-col cols="3">
                      <span class="subtitle-2"> タグ</span>
                      <v-select
                        v-model="tempfilterCriteria.tags"
                        :items="filteredTags"
                        label="選択してください"
                        multiple
                        item-value="uuid"
                        item-text="name"
                        hide-details
                        return-object
                      >
                        <template #prepend-item>
                          <v-text-field
                            v-model="searchTagText"
                            prepend-inner-icon="mdi-magnify"
                            outlined
                            hide-details
                            class="mr-2 ml-2"
                            dense
                          ></v-text-field>
                        </template>
                      </v-select>
                    </v-col>
                    <v-col cols="3">
                      <span class="subtitle-2"> 部署 </span>
                      <v-select
                        v-model="tempfilterCriteria.departments"
                        :items="filteredDepartments"
                        item-value="uuid"
                        item-text="name"
                        label="選択してください"
                        multiple
                        return-object
                      >
                        <template #prepend-item>
                          <v-text-field
                            v-model="searchDepartmentText"
                            prepend-inner-icon="mdi-magnify"
                            outlined
                            hide-details
                            class="mr-2 ml-2"
                            dense
                          ></v-text-field>
                        </template>
                      </v-select>
                    </v-col>
                  </v-row>
                </v-card-text>
                <v-card-actions class="justify-end">
                  <v-btn color="cancel" text @click="cancelFilters"
                    >閉じる</v-btn
                  >
                  <v-btn color="primary" text @click="setFilters"
                    >適用する</v-btn
                  >
                </v-card-actions>
              </v-sheet>
            </div>
          </v-expand-transition>
        </div>

        <div class="d-flex flex-row fill-height">
          <div
            class="sds-list-table mr-2"
            :class="{
              'col-12': selectedPdfDisplayOption === 'none',
              'col-6': selectedPdfDisplayOption === 'default',
              'col-8': selectedPdfDisplayOption === 'min',
              'col-5': selectedPdfDisplayOption === 'max',
            }"
          >
            <CompanySdsTable
              class="mt-2"
              :sort-state="sortState"
              :toggle-sort="toggleSort"
              :on-click-product-name="onClickProductName"
              :items-per-page.sync="limit"
              :page.sync="page"
              :total="total"
              :safety-data-sheets.sync="sdses"
              :is-change="isChange"
              :all-sds-check.sync="allSdsCheck"
              :is-loading="isLoadingSdses"
              :active-sds="activeSds"
              @showSdsDetail="showSdsDetail"
              @showPdf="showPdf"
              @fetchItems="
                doFetchCompanySdses(), doFetchCompanySdsesCountWithCondition()
              "
              @exportCreateSimple="exportCreateSimple"
              @exportCreateSimpleV3="exportCreateSimpleV3"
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
        :is-editable="true"
        :selected-sdses="selectedSdses"
        @delete="doDeleteCompanySdses"
        @update="updateSelectedSdses"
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
      :check="activeSds.check"
      :products.sync="activeSds.sds_products"
      :note.sync="activeSds.note"
      :admin-note="activeSds.admin_note"
      :sds-section8-list.sync="activeSds.sds_section8_list"
      :un-number.sync="activeSds.sds_section14.un_number"
      :supplier-confirmed-at.sync="sds.supplier_confirmed_at"
      :has-prev-sds="hasPrevSds"
      :has-next-sds="hasNextSds"
      :product-form-items.sync="productFormItems"
      :material-form-items.sync="materialFormItems"
      :cas-form-items.sync="casFormItems"
      :can-export-create-simple-count.sync="canExportCreateSimpleCount"
      :can-export-create-simple-count-v3.sync="canExportCreateSimpleCountV3"
      :dynamic-lists="dynamicLists"
      :dynamic-list-result="activeSds.dynamic_list_result"
      :assistant-log-cross-checks="activeSds.assistant_log_cross_checks"
      :file-tags="activeSds.tags"
      :departments="activeSds.departments"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanySds="
        (newTags, newDepartments) =>
          doUpdateCompanySds(activeSds.uuid, activeSds, newTags, newDepartments)
      "
      @cancelEdit="cancelEdit(activeSds.uuid)"
      @exportCreateSimple="exportCreateSimple(activeSds.uuid)"
      @exportCreateSimpleV3="exportCreateSimpleV3(activeSds.uuid)"
      @openReanalysisSdsModal="openReanalysisSdsModal(activeSds.uuid)"
      @editDynamicListResult="editDynamicListResult"
      @addDynamicListResult="addDynamicListResult"
      @deleteDynamicListResult="deleteDynamicListResult"
    />
    <DownloadProgress
      :dialog-show="dialogShow"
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
import { commitAddNotification } from '@/store/main/mutations';
import { computed, defineComponent, onMounted, ref, watch, Ref } from 'vue';
import { NavigationGuardNext, Route } from 'vue-router';
import { DynamicList } from '@/interfaces/api/general/dynamicList';
import { FormItem } from '@/interfaces/lib/model';
import { SdsDynamicListResult } from '@/interfaces/model/general/sds';
import { Department } from '@/interfaces/model/general/department';
import { FilterCriteria } from '@/lib/filterCriteria';
import { MAX_LIMIT } from '@/lib/constant';
import { StatusId } from '@/lib/enum';
import { pdfDisplayOptions, statusList } from '@/lib/formItem';
import { removeLastPdfExtension } from '@/lib/formatter';
import { casNumberPattern } from '@/lib/regex';
import router from '@/router';
import { store } from '@/store/index';
import { readDepartments } from '@/store/main/getters';
import {
  dispatchCancelCreateSimpleExportRequest,
  dispatchCreateReanalysisSds,
  dispatchDeleteDynamicListResult,
  dispatchGetDynamicLists,
  dispatchGetExportCreateSimple,
  dispatchGetExportCreateSimpleV3,
  dispatchPostDynamicListResult,
  dispatchPutDynamicListResult,
  dispatchUpdateCompanySdses,
} from '@/store/main/actionsMain';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import CompanySdsTable from '@/views/components/views/dashboard/CompanySdsTable.vue';
import DownloadProgress from '@/views/components/views/dashboard/DownloadProgress.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsSearchForm from '@/views/components/views/dashboard/SdsSearchForm.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';
import {
  SdsTable,
  useSdsComposable,
  SortState,
} from '@/views/composables/main/general/useSds';
import ExportSdsDialog from '@/views/components/views/dashboard/ExportSdsDialog.vue';
import { TagResponse } from '@/interfaces/model/general/tag';
import { UpdateCompanySdsesRequestBody } from '@/interfaces/api/general/company';
import { useTagComposable } from '@/views/composables/main/general/useTag';
import { useDepartmentComposable } from '@/views/composables/main/general/useDepartment';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { NewSds } from '@/lib/constructor/model/general/sds';

const DefaultSds = { ...NewSds, check: false };

export default defineComponent({
  components: {
    BottomSheet,
    CompanySdsTable,
    SdsTableDrawer,
    SdsSearchForm,
    PdfViewer,
    DownloadProgress,
    ExportSdsDialog,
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
  props: {
    isExporting: Boolean,
  },
  setup() {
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
    const allStatusIdList = StatusId.values();
    const canExportCreateSimpleCount = ref<number>(0);
    const canExportCreateSimpleCountV3 = ref<number>(0);
    const dialogShow = ref<boolean>(false);
    const reanalysisSdsModalShow = ref<boolean>(false);
    const isChange = ref<number>(0);
    const isOpenExportDialog = ref(false);

    const searchUserText = ref<string>('');
    const searchTagText = ref<string>('');
    const searchDepartmentText = ref<string>('');

    const isDialogVisibleRevisedAtStartDate = ref(false);
    const isDialogVisibleRevisedAtEndDate = ref(false);
    const isDialogVisibleCreatedAtStartDate = ref(false);
    const isDialogVisibleCreatedAtEndDate = ref(false);

    const saveDate = (state) => {
      if (state == 1) {
        isDialogVisibleRevisedAtStartDate.value = false;
      }
      if (state == 2) {
        isDialogVisibleRevisedAtEndDate.value = false;
      }
      if (state == 3) {
        isDialogVisibleCreatedAtStartDate.value = false;
      }
      if (state == 4) {
        isDialogVisibleCreatedAtEndDate.value = false;
      }
    };

    const openExportDialog = (): void => {
      isOpenExportDialog.value = true;
    };
    const closeExportDialog = (): void => {
      isOpenExportDialog.value = false;
    };

    const reanalysisSdsComment = ref<{
      comment: string;
      sds_id: string;
    }>({
      comment: '',
      sds_id: '',
    });
    const dynamicLists = ref<Array<DynamicList>>([]);
    const activeSds = ref<SdsTable>(DefaultSds);
    const selectableStatusList: Array<StatusId> = StatusId.getDropdownOptions();
    const statusTextList: Array<string> = Array.from(
      new Set(selectableStatusList.map((status) => status.groupId))
    );

    const isTagSelected = (item) => {
      return filterCriteria.value.tags.some((tag) => tag.id === item.id);
    };

    const isUserSelected = (item) => {
      return filterCriteria.value.uploadUsers.some(
        (user) => user === item.uuid
      );
    };

    const departments = computed(() => readDepartments(store));
    const {
      sds,
      sdses,
      total,
      pdfBlob,
      companyUploadUsers,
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
    const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
    const { tags, getCompanyTag } = useTagComposable();

    const sortState = ref<SortState>({
      name: 'none',
      revised_at: 'none',
      created_at: 'none',
    });

    const getFullName = (userId: string): string => {
      const user = companyUploadUsers.value.find(
        (user) => user.uuid === userId
      );
      return user
        ? `${user.last_name || 'Unknown'} ${user.first_name || ''}`
        : '';
    };

    const onClickProductName = (name: string): void => {
      filterCriteria.value.productName = name;
      applyFilters();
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

      applyFilters();
    };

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

    watch(allSdsCheck, (next) => {
      sdses.value.forEach((row) => (row.check = next));
    });

    watch(showSdsDetailView, (next) => {
      if (next === false) {
        activeSds.value = DefaultSds;
      }
    });

    const selectedSdses = computed(() => {
      return sdses.value.filter((row) => row.check === true);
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

    const showSdsDetail = async (item: any, index: number): Promise<void> => {
      await doFetchCompanySds(item.uuid);
      await doFetchPdf(item.uuid);

      showSdsDetailView.value = true;
      activeSds.value = item;
      isLoadingSds.value = true;

      canExportCreateSimpleCount.value = 0;
      canExportCreateSimpleCountV3.value = 0;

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
      await fetchCompanySds({
        sdsId: sdsId,
        companyId: store.state.main.company.uuid,
      });
    };

    const doFetchCompanyUploadUsers = async (): Promise<void> => {
      //fetch users from the same company with the current user
      await fetchCompanyUploadUsers({
        companyId: store.state.main.company.uuid,
      });
    };

    const doFetchCompanySdses = async (): Promise<void> => {
      isLoadingSdses.value = true;

      await fetchCompanySdses({
        limit: limit.value,
        page: page.value - 1,
        keywordList: keywordList.value,
        companyId: store.state.main.company.uuid,
        statusIdList: filterCriteria.value.statusGroupId.length
          ? selectableStatusList
              .filter((statusId) =>
                filterCriteria.value.statusGroupId.includes(statusId.groupId)
              )
              .map((statusId) => statusId.value)
          : allStatusIdList,
        sortState: sortState.value,
        userIdList: filterCriteria.value.uploadUsers.length
          ? filterCriteria.value.uploadUsers
          : [],
        tagIdList: filterCriteria.value.tags.length
          ? filterCriteria.value.tags.map((tag) => tag.id)
          : [],
        departmentIdList: filterCriteria.value.departments.map((d) => d.uuid),
        sdsName: filterCriteria.value.sdsName,
        productName: filterCriteria.value.productName,
        revisedAtStartDate: filterCriteria.value.revisedAtStartDate,
        revisedAtEndDate: filterCriteria.value.revisedAtEndDate,
        createdAtStartDate: filterCriteria.value.createdAtStartDate,
        createdAtEndDate: filterCriteria.value.createdAtEndDate,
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
        hasAssistantLogCannotAnalysis: false,
      });

      isLoadingSdses.value = false;
    };

    const doFetchCompanySdsesCountWithCondition = async (): Promise<void> => {
      isLoadingSdses.value = true;

      await fetchCompanySdsesCountWithCondition({
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
        sdsName: filterCriteria.value.sdsName,
        productName: filterCriteria.value.productName,
        revisedAtStartDate: filterCriteria.value.revisedAtStartDate,
        revisedAtEndDate: filterCriteria.value.revisedAtEndDate,
        createdAtStartDate: filterCriteria.value.createdAtStartDate,
        createdAtEndDate: filterCriteria.value.createdAtEndDate,
        statusIdList: filterCriteria.value.statusGroupId.length
          ? selectableStatusList
              .filter((statusId) =>
                filterCriteria.value.statusGroupId.includes(statusId.groupId)
              )
              .map((statusId) => statusId.value)
          : allStatusIdList,
        userIdList: filterCriteria.value.uploadUsers.length
          ? filterCriteria.value.uploadUsers
          : [],
        departmentIdList: filterCriteria.value.departments.map((d) => d.uuid),
        tagIdList: filterCriteria.value.tags.length
          ? filterCriteria.value.tags.map((tag) => tag.id)
          : [],
      });

      isLoadingSdses.value = false;
    };

    const doFetchCompanySdsesCount = async (): Promise<void> => {
      isLoadingSdses.value = true;

      await fetchCompanySdsesCount({
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
      });

      isLoadingSdses.value = false;
    };

    const doDeleteCompanySdses = async (): Promise<void> => {
      const checkedFileList = sdses.value.filter((row) => row.check === true);

      await deleteCompanySdses({
        companyId: store.state.main.company.uuid,
        form: {
          sds_uuid_list: checkedFileList.map((x) => x.uuid),
        },
      });
      await doFetchCompanySdses();
      await doFetchCompanySdsesCount();
      await doFetchCompanySdsesCountWithCondition();
    };

    const doUpdateCompanySds = async (
      sdsId: string,
      data: SdsTable,
      tags: TagResponse[],
      departments: Department[]
    ): Promise<void> => {
      await updateCompanySds(store.state.main.company.uuid, sdsId, {
        name: data.name,
        department_id_list: departments.map((d) => d.uuid),
        tag_id_list: tags.map((t) => t.id),
        note: data.note,
        status_id: data.status_id,
        published_at: data.published_at,
        revised_at: data.revised_at,
        assessed_at: data.assessed_at,
        updated_by: store.state.main.userProfile.uuid,
        supplier_confirmed_at: data.supplier_confirmed_at,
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
                  is_stated: s3.is_stated,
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
                  unit_id: f.unit_id,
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
                  unit_id: f.unit_id,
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
      await doFetchCompanySds(data.uuid);
      await doFetchCompanySdses();
      await doFetchCompanySdsesCount();
      await doFetchCompanySdsesCountWithCondition();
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

    const downloadExportData = async (): Promise<void> => {
      const params = new URLSearchParams(location.href.split('?')[1]);
      const isExport = params.get('export');

      // eslint-disable-next-line no-extra-boolean-cast
      if (!!isExport) {
        const link = document.createElement('a');
        const bucket = params.get('bucket');
        const companyId = params.get('companyId');
        const filename = params.get('filename'); // 「タイムスタンプ値.SDS一覧.拡張子」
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
        const response = await fetch(url);
        const blob = await response.blob();
        const newBlob = new Blob([blob]);
        const objUrl = window.URL.createObjectURL(newBlob);
        link.href = objUrl;

        const tmp = filename?.split('.');
        const downloadFilename = tmp ? `${tmp[1]}.${tmp[2]}` : 'SDS一覧.xlsx';
        link.download = downloadFilename;
        link.click();
      }
    };

    const cancelEdit = async (sdsId: string): Promise<void> => {
      isLoadingSds.value = true;
      isChange.value++;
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
      isChange.value++;
      isLoadingSds.value = false;
    };

    const confirmSave = (event): void => {
      if (isEditing.value) {
        event.preventDefault();
        event.returnValue = '編集中の作業は保存されませんが、よろしいですか？';
      }
    };

    const exportCreateSimple = async (sdsId): Promise<void> => {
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
      } catch (error) {
        console.log(error);
      } finally {
        dialogShow.value = false;
      }
    };

    const exportCreateSimpleV3 = async (sdsId): Promise<void> => {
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
          link.download = `${fileName}_${timestampString}_CREATE SIMPLE v3.0.2.zip`;
          document.body.appendChild(link);

          link.click();

          document.body.removeChild(link);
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

    const filterCriteria: Ref<FilterCriteria> = ref({
      statusGroupId: [], // Keep the status filter
      uploadUsers: [], // Add a filter for the upload user
      tags: [], //Add a filter for the tags
      departments: [], // Add a filter for the department
      sdsName: '',
      productName: '',
      revisedAtStartDate: '',
      revisedAtEndDate: '',
      createdAtStartDate: '',
      createdAtEndDate: '',
    });

    const tempfilterCriteria: Ref<FilterCriteria> = ref({
      statusGroupId: [], // Keep the status filter
      uploadUsers: [], // Add a filter for the upload user
      tags: [], //Add a filter for the tags
      departments: [], // Add a filter for the department
      sdsName: '',
      productName: '',
      revisedAtStartDate: '',
      revisedAtEndDate: '',
      createdAtStartDate: '',
      createdAtEndDate: '',
    });

    const hasFilterCriteria = computed(() => {
      return (
        filterCriteria.value.statusGroupId.length ||
        filterCriteria.value.uploadUsers.length ||
        filterCriteria.value.tags.length ||
        filterCriteria.value.departments.length ||
        filterCriteria.value.sdsName ||
        filterCriteria.value.productName ||
        filterCriteria.value.revisedAtStartDate ||
        filterCriteria.value.revisedAtEndDate ||
        filterCriteria.value.createdAtStartDate ||
        filterCriteria.value.createdAtEndDate
      );
    });

    const isFilterPanelVisible = ref(false);

    const toggleFilterPane = (): void => {
      isFilterPanelVisible.value = !isFilterPanelVisible.value;
    };

    const removeStatusGroupId = async (index: string): Promise<void> => {
      filterCriteria.value.statusGroupId =
        filterCriteria.value.statusGroupId.filter((value) => value !== index);
      tempfilterCriteria.value.statusGroupId = [
        ...filterCriteria.value.statusGroupId,
      ];
      applyFilters();
    };

    const removeUploadUserId = async (index: string): Promise<void> => {
      filterCriteria.value.uploadUsers =
        filterCriteria.value.uploadUsers.filter((value) => value !== index);
      tempfilterCriteria.value.uploadUsers = [
        ...filterCriteria.value.uploadUsers,
      ];
      applyFilters();
    };

    const removeTagsId = async (index: number): Promise<void> => {
      filterCriteria.value.tags = filterCriteria.value.tags.filter(
        (value) => value.id !== index
      );
      tempfilterCriteria.value.tags = [...filterCriteria.value.tags];
      applyFilters();
    };

    const removeDepartmentId = async (uuid: string): Promise<void> => {
      filterCriteria.value.departments =
        filterCriteria.value.departments.filter((d) => d.uuid !== uuid);
      tempfilterCriteria.value.departments = [
        ...filterCriteria.value.departments,
      ];
      applyFilters();
    };

    const removeSdsName = async (): Promise<void> => {
      filterCriteria.value.sdsName = '';
      tempfilterCriteria.value.sdsName = '';
      applyFilters();
    };

    const removeProductName = async (): Promise<void> => {
      filterCriteria.value.productName = '';
      tempfilterCriteria.value.productName = '';
      applyFilters();
    };

    const removeRevisedAtStartDate = async (): Promise<void> => {
      filterCriteria.value.revisedAtStartDate = '';
      tempfilterCriteria.value.revisedAtStartDate = '';
      applyFilters();
    };

    const removeRevisedAtEndDate = async (): Promise<void> => {
      filterCriteria.value.revisedAtEndDate = '';
      tempfilterCriteria.value.revisedAtEndDate = '';
      applyFilters();
    };

    const removeCreatedAtStartDate = async (): Promise<void> => {
      filterCriteria.value.createdAtStartDate = '';
      tempfilterCriteria.value.createdAtStartDate = '';
      applyFilters();
    };

    const removeCreatedAtEndDate = async (): Promise<void> => {
      filterCriteria.value.createdAtEndDate = '';
      tempfilterCriteria.value.createdAtEndDate = '';
      applyFilters();
    };

    const applyFilters = async (): Promise<void> => {
      resetPagenation();
      doFetchCompanySdses();
      doFetchCompanySdsesCountWithCondition();
    };

    const resetFilters = async (): Promise<void> => {
      filterCriteria.value.statusGroupId = [];
      filterCriteria.value.uploadUsers = [];
      filterCriteria.value.tags = [];
      filterCriteria.value.departments = [];
      filterCriteria.value.sdsName = '';
      filterCriteria.value.productName = '';
      filterCriteria.value.revisedAtStartDate = '';
      filterCriteria.value.revisedAtEndDate = '';
      filterCriteria.value.createdAtStartDate = '';
      filterCriteria.value.createdAtEndDate = '';
      tempfilterCriteria.value = { ...filterCriteria.value };
      applyFilters();
    };

    const setFilters = async (): Promise<void> => {
      filterCriteria.value = { ...tempfilterCriteria.value };
      applyFilters();
    };

    const cancelFilters = async (): Promise<void> => {
      isFilterPanelVisible.value = false;
    };

    const checkLocalStorageAvailable = (): boolean => {
      try {
        localStorage.setItem('test', 'test');
        localStorage.removeItem('test');
        return true;
      } catch (error) {
        return false;
      }
    };

    const updateSelectedSdses = async (
      form: Omit<UpdateCompanySdsesRequestBody, 'sds_uuid_list'>
    ) => {
      const res = await dispatchUpdateCompanySdses(store, {
        companyId: store.state.main.company.uuid,
        data: {
          ...form,
          sds_uuid_list: selectedSdses.value.map((sds) => sds.uuid),
        },
      });
      if (res && res.data) {
        commitAddNotification(store, {
          content: '選択したSDSを更新しました。',
          color: 'success',
        });
      }
      await doFetchCompanySdses();
    };

    const filteredUsers = computed(() => {
      const usersWithFullName = companyUploadUsers.value.map((user) => ({
        ...user,
        full_name:
          `${user.last_name} ${user.middle_name} ${user.first_name}`.toLowerCase(),
      }));

      if (searchUserText.value === '') {
        return usersWithFullName;
      }

      return usersWithFullName.filter((user) => {
        return user.full_name.includes(searchUserText.value.toLowerCase());
      });
    });

    const filteredTags = computed(() => {
      if (searchTagText.value === '') {
        return tags.value;
      }
      return tags.value.filter((item) => {
        const tag_name = `${item.name}`.toLowerCase();
        return tag_name.includes(searchTagText.value.toLowerCase());
      });
    });

    const filteredDepartments = computed(() => {
      if (searchDepartmentText.value === '') {
        return departments.value;
      }
      return departments.value.filter((item) => {
        const departments_name = `${item.name}`.toLowerCase();
        return departments_name.includes(
          searchDepartmentText.value.toLowerCase()
        );
      });
    });

    onMounted(async (): Promise<void> => {
      if (!checkLocalStorageAvailable())
        console.log('Unable to access LocalStorage.');
      if (checkLocalStorageAvailable()) {
        const savedCriteria = localStorage.getItem('sdsFilterCriteria');
        filterCriteria.value = savedCriteria
          ? JSON.parse(savedCriteria)
          : filterCriteria.value;
      }
      downloadExportData();
      window.onbeforeunload = confirmSave;
      await getCompanyTag();
      await doFetchCompanyUploadUsers();
      await getCompanyDepartments();

      if (
        router.currentRoute.query.uuid &&
        typeof router.currentRoute.query.uuid === 'string'
      ) {
        const uuid = router.currentRoute.query.uuid;
        await doFetchCompanySds(uuid);
        keywordList.value.push(sds.value.name);

        await doFetchCompanySdses();
        await doFetchCompanySdsesCount();
        await doFetchCompanySdsesCountWithCondition();
        fetchDynamicLists();

        currentIndex.value = sdses.value.findIndex((x) => x.uuid === uuid);
        const item = sdses.value.find((x) => x.uuid === uuid);
        if (item) {
          showSdsDetail(item, sdses.value.indexOf(item));
        }
      } else {
        await doFetchCompanySdses();
        await doFetchCompanySdsesCount();
        await doFetchCompanySdsesCountWithCondition();
        fetchDynamicLists();
      }

      watch(
        filterCriteria,
        (newValue) => {
          if (!checkLocalStorageAvailable())
            console.log('Unable to access LocalStorage.');
          if (checkLocalStorageAvailable())
            localStorage.setItem('sdsFilterCriteria', JSON.stringify(newValue));
        },
        { deep: true, immediate: true }
      );
    });

    return {
      sortState,
      toggleSort,
      companyUploadUsers,
      keywordList,
      pdfBlob,
      pdfName,
      limit,
      total,
      checkLocalStorageAvailable,
      page,
      statusList,
      allSdsCheck,
      pdfDisplayOptions,
      sds,
      sdses,
      isLoadingSdses,
      isLoadingSds,
      isEditing,
      isTagSelected,
      isUserSelected,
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
      doDeleteCompanySdses,
      doUpdateCompanySds,
      cancelEdit,
      resetPagenation,
      doFetchCompanySdses,
      doFetchCompanySdsesCount,
      doFetchCompanySdsesCountWithCondition,
      doFetchCompanySds,
      doFetchPdf,
      downloadExportData,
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
      selectableStatusList,
      statusTextList,
      isFilterPanelVisible,
      filterCriteria,
      tempfilterCriteria,
      toggleFilterPane,
      removeStatusGroupId,
      removeUploadUserId,
      removeTagsId,
      applyFilters,
      resetFilters,
      setFilters,
      cancelFilters,
      getFullName,
      tags,
      departments,
      removeDepartmentId,
      removeSdsName,
      removeProductName,
      removeRevisedAtStartDate,
      removeRevisedAtEndDate,
      removeCreatedAtStartDate,
      removeCreatedAtEndDate,
      hasFilterCriteria,
      isChange,
      updateSelectedSdses,
      selectedSdses,
      hasPermission,
      P,
      isOpenExportDialog,
      openExportDialog,
      closeExportDialog,
      isDialogVisibleRevisedAtStartDate,
      isDialogVisibleRevisedAtEndDate,
      isDialogVisibleCreatedAtStartDate,
      isDialogVisibleCreatedAtEndDate,
      searchUserText,
      searchTagText,
      searchDepartmentText,
      filteredUsers,
      filteredTags,
      filteredDepartments,
      saveDate,
      onClickProductName,
    };
  },
});
</script>
