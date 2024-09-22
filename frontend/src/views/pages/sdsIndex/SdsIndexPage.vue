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
              resetSelectedSdses(),
                resetPagenation(),
                doFetchCompanySdses(),
                doFetchCompanySdsesCountWithCondition()
            "
          />

          <v-btn
            class="ml-5 custom-form-item primary--text"
            outlined
            :disabled="isLoadingSdses"
            @click="
              resetSelectedSdses(),
                resetPagenation(),
                doFetchCompanySdses(),
                doFetchCompanySdsesCountWithCondition()
            "
          >
            検索する
          </v-btn>

          <v-btn
            outlined
            class="ml-5 custom-form-item primary--text"
            :disabled="isLoadingSdses"
            @click="toggleFilterPane"
          >
            <v-icon left>mdi-filter</v-icon>
            フィルター
          </v-btn>

          <v-spacer></v-spacer>
          <ExportSds :selected-sdses="selectedSdses" :sdses-filter="sdsesFilter" />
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
                        item-value="groupId"
                        :label="statusLabel"
                        multiple
                      >
                        <template #selection="{ item }">
                          <v-chip :class="item.state" text-color="white" small>
                            {{ item.groupId }}
                          </v-chip>
                        </template>
                        <template #item="{ item, attrs, on }">
                          <v-list-item
                            v-slot="{ active }"
                            v-bind="attrs"
                            v-on="on"
                          >
                            <v-list-item-action>
                              <v-checkbox :input-value="active"> </v-checkbox>
                            </v-list-item-action>
                            <v-list-item-content>
                              <v-list-item-title>
                                <v-row no-gutters align="center">
                                  <v-chip
                                    :class="item.state"
                                    text-color="white"
                                    small
                                  >
                                    {{ item.groupId }}
                                  </v-chip>
                                </v-row>
                              </v-list-item-title>
                            </v-list-item-content>
                          </v-list-item>
                        </template>
                      </v-select>
                    </v-col>
                    <v-col cols="3">
                      <span class="subtitle-2"> アップロードユーザー</span>
                      <v-select
                        v-model="tempfilterCriteria.uploadUsers"
                        :items="filteredUsers"
                        item-value="uuid"
                        item-text="full_name"
                        :label="uploadUsersLabel"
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
                        :label="tagsLabel"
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
                        :label="departmentsLabel"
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

        <CompanySdsTable
          class="fill-height mt-2"
          :sort-state="sortState"
          :toggle-sort="toggleSort"
          :on-click-product-name="onClickProductName"
          :items-per-page.sync="limit"
          :page.sync="page"
          :total="total"
          :safety-data-sheets.sync="sdses"
          :is-change="isChange"
          :is-loading="isLoadingSdses"
          :active-sds="activeSds"
          :selected-sdses="selectedSdses"
          :is-selected-all-sdses="isSelectedAllSdses"
          :is-selected-indeterminate-sdses="isSelectedIndeterminateSdses"
          :is-selected-whole-sdses="isSelectedWholeSdses"
          :toggle-selected-sds="toggleSelectedSds"
          :toggle-all-selected-sdses="toggleAllSelectedSdses"
          :toggle-whole-selected-sdses="toggleWholeSelectedSdses"
          @showSdsDetail="showSdsDetail"
          @fetchItems="
            doFetchCompanySdses(), doFetchCompanySdsesCountWithCondition()
          "
          @exportCreateSimple="exportCreateSimple"
          @exportCreateSimpleV3="exportCreateSimpleV3"
        />
      </div>

      <SdsBottomSheet
        :is-editable="true"
        :selected-sdses="selectedSdses"
        :is-selected-all-sdses="isSelectedAllSdses"
        :is-selected-whole-sdses="isSelectedWholeSdses"
        :is-loading-update="isLoadingUpdate"
        :is-loading-delete="isLoadingDelete"
        :total="total"
        :toggle-whole-selected-sdses="toggleWholeSelectedSdses"
        :reset-selected-sdses="resetSelectedSdses"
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
      :products.sync="activeSds.sds_products"
      :note.sync="activeSds.note"
      :admin-note="activeSds.admin_note"
      :sds-section8-list.sync="activeSds.sds_section8_list"
      :un-number.sync="activeSds.sds_section14.un_number"
      :supplier-confirmed-at.sync="activeSds.supplier_confirmed_at"
      :assessed-at.sync="activeSds.assessed_at"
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
      :departments.sync="activeSds.departments"
      :company-departments="companyDepartments"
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
import { FormItem, Status } from '@/interfaces/lib/model';
import { Sds, SdsDynamicListResult } from '@/interfaces/model/general/sds';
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
import SdsBottomSheet from '@/views/dashboard/bottomSheet/SdsBottomSheet.vue';
import CompanySdsTable from '@/views/dashboard/CompanySdsTable.vue';
import DownloadProgress from '@/views/dashboard/DownloadProgress.vue';
import SdsSearchForm from '@/views/dashboard/SdsSearchForm.vue';
import SdsTableDrawer from '@/views/dashboard/sdsDrawer/SdsTableDrawer.vue';
import { useSdsComposable, SortState } from '@/composables/useSds';
import ExportSds from '@/views/pages/sdsIndex/ExportSds.vue';
import { TagResponse } from '@/interfaces/model/general/tag';
import {
  UpdateCompanySdsesRequestBody,
  CompanySdsesFilter,
} from '@/interfaces/api/general/company';
import { useTagComposable } from '@/composables/useTag';
import { useSelectedItemsComposable } from '@/composables/useSelectedItems';
import { useDepartmentComposable } from '@/composables/useDepartment';
import { usePermissionComposable } from '@/composables/usePermission';
import { NewSds } from '@/lib/constructor/model/general/sds';

export default defineComponent({
  components: {
    SdsBottomSheet,
    CompanySdsTable,
    SdsTableDrawer,
    SdsSearchForm,
    DownloadProgress,
    ExportSds,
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
    const showSdsDetailView = ref<boolean>(false);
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
    const isLoadingUpdate = ref<boolean>(false);
    const isLoadingDelete = ref<boolean>(false);
    const allStatusIdList = StatusId.values();
    const canExportCreateSimpleCount = ref<number>(0);
    const canExportCreateSimpleCountV3 = ref<number>(0);
    const dialogShow = ref<boolean>(false);
    const reanalysisSdsModalShow = ref<boolean>(false);
    const isChange = ref<number>(0);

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

    const reanalysisSdsComment = ref<{
      comment: string;
      sds_id: string;
    }>({
      comment: '',
      sds_id: '',
    });
    const dynamicLists = ref<Array<DynamicList>>([]);
    const activeSds = ref<Sds>(NewSds);
    const selectableStatusList: Array<StatusId> = StatusId.getDropdownOptions();
    const statusTextList: Array<Status> = Array.from(
      new Set(
        selectableStatusList.map((status) => ({
          value: status.value,
          groupId: status.groupId,
          state: StatusId.getStatusFromStatusId(status.value),
        }))
      )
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
      deleteCompanySdses,
    } = useSdsComposable();
    const { getCompanyDepartments, companyDepartments } =
      useDepartmentComposable();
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

    watch(showSdsDetailView, (next) => {
      if (next === false) {
        activeSds.value = NewSds;
      }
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

    const showSdsDetail = async (item: Sds, index: number): Promise<void> => {
      await doFetchCompanySds(item.uuid);
      await doFetchPdf(item.uuid);

      showSdsDetailView.value = true;
      activeSds.value = sds.value;
      isLoadingSds.value = true;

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

      isLoadingSds.value = false;
    };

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

    /** this function is deprecated. please use sdsesFilter */
    const getSdsesFilter: CompanySdsesFilter = () => {
      return {
        keyword_list: keywordList.value,
        status_id_list: filterCriteria.value.statusGroupId.length
          ? selectableStatusList
              .filter((statusId) =>
                filterCriteria.value.statusGroupId.includes(statusId.groupId)
              )
              .map((statusId) => statusId.value)
          : allStatusIdList,
        user_id_list: filterCriteria.value.uploadUsers.length
          ? filterCriteria.value.uploadUsers
          : [],
        tag_id_list: filterCriteria.value.tags.length
          ? filterCriteria.value.tags.map((tag) => tag.id)
          : [],
        department_id_list: filterCriteria.value.departments.map((d) => d.uuid),
        sds_name: filterCriteria.value.sdsName,
        product_name: filterCriteria.value.productName,
        revised_at_start_date: filterCriteria.value.revisedAtStartDate,
        revised_at_end_date: filterCriteria.value.revisedAtEndDate,
        created_at_start_date: filterCriteria.value.createdAtStartDate,
        created_at_end_date: filterCriteria.value.createdAtEndDate,
        has_product: true,
        has_section1: false,
        has_section2: false,
        has_section3: true,
        has_section8: false,
        has_section8_acgih: false,
        has_section8_jsoh: false,
        has_section8_dnel_dmel: false,
        has_section9: false,
        hass_ection14: true,
        has_section15: false,
        has_assistant_log_cannot_analysis: false,
      };
    };

    const doFetchCompanySdses = async (): Promise<void> => {
      isLoadingSdses.value = true;
      await fetchCompanySdses({
        companyId: store.state.main.company.uuid,
        data: {
          limit: limit.value,
          page: page.value - 1,
          sortState: sortState.value,
          ...getSdsesFilter(),
        },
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
      isLoadingDelete.value = true;
      try {
        await deleteCompanySdses({
          companyId: store.state.main.company.uuid,
          data: {
            sds_uuid_list: isSelectedWholeSdses.value
              ? []
              : selectedSdses.value.map((sds) => sds.uuid),
            is_selected_whole_sdses: isSelectedWholeSdses.value,
            ...getSdsesFilter(),
          },
        });
        await doFetchCompanySdses();
        await doFetchCompanySdsesCount();
        await doFetchCompanySdsesCountWithCondition();
        resetSelectedSdses();
      } catch (error) {
        console.log(error);
      } finally {
        isLoadingDelete.value = false;
      }
    };

    const doUpdateCompanySds = async (
      sdsId: string,
      data: Sds,
      tags: TagResponse[],
      departments: Department[]
    ): Promise<void> => {
      await updateCompanySds(
        store.state.main.company.uuid,
        sdsId,
        data,
        departments,
        tags,
        store.state.main.userProfile
      );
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
        showAll: false,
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
          //for type guard
          if (!exportSds) {
            return;
          }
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
          link.click();
          URL.revokeObjectURL(link.href);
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
          //for type guard
          if (!exportSds) {
            return;
          }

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
      resetSelectedSdses();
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
      isLoadingUpdate.value = true;
      try {
        const res = await dispatchUpdateCompanySdses(store, {
          companyId: store.state.main.company.uuid,
          data: {
            ...form,
            sds_uuid_list: isSelectedWholeSdses.value
              ? []
              : selectedSdses.value.map((sds) => sds.uuid),
            is_selected_whole_sdses: isSelectedWholeSdses.value,
            ...getSdsesFilter(),
          },
        });
        if (res && res.data) {
          commitAddNotification(store, {
            content: '選択したSDSを更新しました。',
            color: 'success',
          });
        }
        await doFetchCompanySdses();
      } catch (error) {
        console.log(error);
      } finally {
        isLoadingUpdate.value = false;
      }
    };

    const statusLabel = computed(() => {
      return tempfilterCriteria.value.statusGroupId.length === 0
        ? '選択してください'
        : '';
    });
    const uploadUsersLabel = computed(() => {
      return tempfilterCriteria.value.uploadUsers.length === 0
        ? '選択してください'
        : '';
    });
    const tagsLabel = computed(() => {
      return tempfilterCriteria.value.tags.length === 0
        ? '選択してください'
        : '';
    });
    const departmentsLabel = computed(() => {
      return tempfilterCriteria.value.departments.length === 0
        ? '選択してください'
        : '';
    });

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

    const sdsesFilter = computed((): CompanySdsesFilter => ({
      keyword_list: keywordList.value,
        status_id_list: filterCriteria.value.statusGroupId.length
          ? selectableStatusList
              .filter((statusId) =>
                filterCriteria.value.statusGroupId.includes(statusId.groupId)
              )
              .map((statusId) => statusId.value)
          : allStatusIdList,
        user_id_list: filterCriteria.value.uploadUsers.length
          ? filterCriteria.value.uploadUsers
          : [],
        tag_id_list: filterCriteria.value.tags.length
          ? filterCriteria.value.tags.map((tag) => tag.id)
          : [],
        department_id_list: filterCriteria.value.departments.map((d) => d.uuid),
        sds_name: filterCriteria.value.sdsName,
        product_name: filterCriteria.value.productName,
        revised_at_start_date: filterCriteria.value.revisedAtStartDate,
        revised_at_end_date: filterCriteria.value.revisedAtEndDate,
        created_at_start_date: filterCriteria.value.createdAtStartDate,
        created_at_end_date: filterCriteria.value.createdAtEndDate,
        has_product: true,
        has_section1: false,
        has_section2: false,
        has_section3: true,
        has_section8: false,
        has_section8_acgih: false,
        has_section8_jsoh: false,
        has_section8_dnel_dmel: false,
        has_section9: false,
        hass_ection14: true,
        has_section15: false,
        has_assistant_log_cannot_analysis: false,
    }));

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
      pdfDisplayOptions,
      sds,
      sdses,
      selectedSdses,
      isSelectedAllSdses,
      isSelectedIndeterminateSdses,
      isSelectedWholeSdses,
      toggleSelectedSds,
      toggleAllSelectedSdses,
      toggleWholeSelectedSdses,
      resetSelectedSdses,
      sdsesFilter,
      isLoadingDelete,
      isLoadingUpdate,
      isLoadingSdses,
      isLoadingSds,
      isEditing,
      isTagSelected,
      isUserSelected,
      showSdsDetailView,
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
      getSdsesFilter,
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
      hasPermission,
      P,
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
      statusLabel,
      uploadUsersLabel,
      tagsLabel,
      departmentsLabel,
      saveDate,
      onClickProductName,
      companyDepartments,
    };
  },
});
</script>

<style scoped lang="scss">
::v-deep .v-chip.before {
  background: #616161 !important;
}
::v-deep .v-chip.analyzing {
  background: #1976d2 !important;
}
::v-deep .v-chip.complete {
  background: #4caf50 !important;
}
::v-deep .v-chip.impossible {
  background: #ff5252 !important;
}
::v-deep .v-chip.check {
  background: #fb8c00 !important;
}
.export-btn {
  font-weight: 700;
}
</style>
