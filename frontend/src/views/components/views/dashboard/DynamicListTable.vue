<template>
  <div>
    <v-btn
      outlined
      class="ml-5 custom-form-item primary--text"
      @click="toggleFilterPane"
    >
      <v-icon left>mdi-filter</v-icon>
      フィルター
    </v-btn>
    <div
      v-if="hasFilterCriteria"
      style="display: flex; justify-content: space-between"
    >
      <div class="py-2 pl-4">
        <div class="d-flex flex-column justify-content-start">
          <span v-if="hasFilterCriteria" class="mr-2 mb-1 body-2"
            >現在の検索条件 :</span
          >
          <div class="d-flex align-center justify-content-start">
            <v-chip
              v-if="filterCriteria.listName"
              close
              small
              class="mr-2"
              @click:close="removeFilter('listName')"
            >
              リスト名: {{ filterCriteria.listName }}
            </v-chip>

            <v-chip
              v-if="filterCriteria.summary"
              close
              small
              class="mr-2"
              @click:close="removeFilter('summary')"
            >
              概要: {{ filterCriteria.summary }}
            </v-chip>

            <v-chip
              v-if="filterCriteria.updatedStartDate"
              close
              small
              class="mr-2"
              @click:close="removeFilter('updatedStartDate')"
            >
              最終更新日開始:
              {{ formatToDate(filterCriteria.updatedStartDate) }}
            </v-chip>

            <v-chip
              v-if="filterCriteria.updatedEndDate"
              close
              small
              class="mr-2"
              @click:close="removeFilter('updatedEndDate')"
            >
              最終更新日終了: {{ formatToDate(filterCriteria.updatedEndDate) }}
            </v-chip>

            <v-chip
              v-if="filterCriteria.createdStartDate"
              close
              small
              class="mr-2"
              @click:close="removeFilter('createdStartDate')"
            >
              作成日開始: {{ formatToDate(filterCriteria.createdStartDate) }}
            </v-chip>

            <v-chip
              v-if="filterCriteria.createdEndDate"
              close
              small
              class="mr-2"
              @click:close="removeFilter('createdEndDate')"
            >
              作成日終了: {{ formatToDate(filterCriteria.createdEndDate) }}
            </v-chip>

            <v-chip
              v-if="filterCriteria.status"
              close
              small
              class="mr-2"
              @click:close="removeFilter('status')"
            >
              ステータス: {{ filterCriteria.status }}
            </v-chip>

            <v-chip
              v-if="filterCriteria.creator"
              close
              small
              class="mr-2"
              @click:close="removeFilter('creator')"
            >
              作成者: {{ filterCriteria.creator }}
            </v-chip>

            <v-chip
              v-for="department in filterCriteria.departments"
              :key="department.uuid"
              close
              small
              class="mr-2"
              @click:close="removeDepartmentFilter(department.uuid)"
            >
              部署: {{ department.name }}
            </v-chip>
            <v-chip
              v-for="department in filterCriteria.departments"
              :key="department.uuid"
              close
              small
              class="mr-2"
              @click:close="removeDepartmentFilter(department.uuid)"
            >
              部署: {{ department.name }}
            </v-chip>
          </div>
        </div>
      </div>
      <v-btn class="text-decoration-underline" text @click="resetFilters"
        >フィルターをクリアする</v-btn
      >
    </div>

    <v-expand-transition>
      <div v-if="isFilterPanelVisible" class="filter-pane">
        <v-sheet class="pa-5" rounded="lg">
          <v-card-title class="d-flex justify-start">
            <span class="py-1 rounded accent-font">
              <v-icon>mdi-filter</v-icon> フィルター
            </span>
          </v-card-title>
          <v-card-text>
            <v-row>
              <v-col cols="3" class="p-2">
                <span class="subtitle-2">リスト名</span>
                <v-text-field
                  v-model="filterCriteriaTemp.listName"
                  class="pt-2 pb-2"
                  type="plain"
                  outlined
                  dense
                ></v-text-field>
              </v-col>
              <v-col cols="3" class="p-2">
                <span class="subtitle-2">概要</span>
                <v-text-field
                  v-model="filterCriteriaTemp.summary"
                  class="pt-2 pb-2"
                  type="plain"
                  outlined
                  dense
                ></v-text-field>
              </v-col>

              <v-col cols="3" class="p-2">
                <span class="subtitle-2">最終更新日</span>

                <v-row class="d-flex align-center pt-2 pl-3">
                  <div class="pr-1 d-flex align-center label-bold">
                    <span>開始</span>
                  </div>
                  <v-col cols="10.9" class="pl-0 input-height">
                    <v-menu
                      v-model="menuUpdatedStartDate"
                      :close-on-content-click="false"
                      transition="scale-transition"
                      offset-y
                      min-width="auto"
                    >
                      <template v-slot:activator="{ on, attrs }">
                        <v-text-field
                          v-model="filterCriteriaTemp.updatedStartDate"
                          append-icon="mdi-calendar"
                          @click:append="menuUpdatedStartDate = true"
                          readonly
                          outlined
                          dense
                          class="mt-0"
                          v-bind="attrs"
                          v-on="on"
                        ></v-text-field>
                      </template>
                      <v-date-picker
                        v-model="filterCriteriaTemp.updatedStartDate"
                        scrollable
                        no-title
                        @input="menuUpdatedStartDate = false"
                      ></v-date-picker>
                    </v-menu>
                  </v-col>
                </v-row>

                <v-row class="d-flex align-center pl-3">
                  <div class="pr-1 d-flex align-center label-bold">
                    <span>終了</span>
                  </div>
                  <v-col cols="10.9" class="pl-0 input-height">
                    <v-menu
                      v-model="menuUpdatedEndDate"
                      :close-on-content-click="false"
                      transition="scale-transition"
                      offset-y
                      min-width="auto"
                    >
                      <template v-slot:activator="{ on, attrs }">
                        <v-text-field
                          v-model="filterCriteriaTemp.updatedEndDate"
                          append-icon="mdi-calendar"
                          @click:append="menuUpdatedEndDate = true"
                          readonly
                          outlined
                          dense
                          class="mt-0"
                          v-bind="attrs"
                          v-on="on"
                        ></v-text-field>
                      </template>
                      <v-date-picker
                        v-model="filterCriteriaTemp.updatedEndDate"
                        scrollable
                        no-title
                        @input="menuUpdatedEndDate = false"
                      ></v-date-picker>
                    </v-menu>
                  </v-col>
                </v-row>
              </v-col>

              <v-col cols="3" class="p-2">
                <span class="subtitle-2">作成日</span>

                <v-row class="d-flex align-center pt-2 pl-3">
                  <div class="pr-1 d-flex align-center label-bold">
                    <span>開始</span>
                  </div>
                  <v-col cols="10.9" class="pl-0 input-height">
                    <v-menu
                      v-model="menuCreatedStartDate"
                      :close-on-content-click="false"
                      transition="scale-transition"
                      offset-y
                      min-width="auto"
                    >
                      <template v-slot:activator="{ on, attrs }">
                        <v-text-field
                          v-model="filterCriteriaTemp.createdStartDate"
                          append-icon="mdi-calendar"
                          @click:append="menuCreatedStartDate = true"
                          readonly
                          outlined
                          dense
                          class="mt-0"
                          v-bind="attrs"
                          v-on="on"
                        ></v-text-field>
                      </template>
                      <v-date-picker
                        v-model="filterCriteriaTemp.createdStartDate"
                        scrollable
                        no-title
                        @input="menuCreatedStartDate = false"
                      ></v-date-picker>
                    </v-menu>
                  </v-col>
                </v-row>

                <v-row class="d-flex align-center pl-3">
                  <div class="pr-1 d-flex align-center label-bold">
                    <span>終了</span>
                  </div>
                  <v-col cols="10.9" class="pl-0 input-height">
                    <v-menu
                      v-model="menuCreatedEndDate"
                      :close-on-content-click="false"
                      transition="scale-transition"
                      offset-y
                      min-width="auto"
                    >
                      <template v-slot:activator="{ on, attrs }">
                        <v-text-field
                          v-model="filterCriteriaTemp.createdEndDate"
                          append-icon="mdi-calendar"
                          @click:append="menuCreatedEndDate = true"
                          readonly
                          outlined
                          dense
                          class="mt-0"
                          v-bind="attrs"
                          v-on="on"
                        ></v-text-field>
                      </template>
                      <v-date-picker
                        v-model="filterCriteriaTemp.createdEndDate"
                        scrollable
                        no-title
                        @input="menuCreatedEndDate = false"
                      ></v-date-picker>
                    </v-menu>
                  </v-col>
                </v-row>
              </v-col>
              <!-- </v-row> -->

              <!-- <v-col cols="3" class="p-2">
                <span class="subtitle-2">ステータス</span>
                <v-select
                  v-model="filterCriteriaTemp.status"
                  :items="statusOptions"
                  outlined
                  dense
                ></v-select>
              </v-col> -->
              <v-col cols="3" class="p-2">
                <span class="subtitle-2">作成者</span>
                <v-text-field
                  v-model="filterCriteriaTemp.creator"
                  class="pt-2 pb-2"
                  type="plain"
                  outlined
                  dense
                ></v-text-field>
              </v-col>
              <!-- <v-col cols="3" class="p-2">
                <span class="subtitle-2">タグ</span>
                <v-select
                  v-model="filterCriteriaTemp.tags"
                  :items="availableTags"
                  outlined
                  dense
                  multiple
                ></v-select>
              </v-col> -->
              <!-- <v-col cols="3" class="p-2">
                <span class="subtitle-2">部署</span>
                <v-select
                  v-model="filterCriteriaTemp.departments"
                  :items="filteredDepartments"
                  item-value="uuid"
                  item-text="name"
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
              </v-col> -->
            </v-row>
          </v-card-text>
          <v-card-actions class="justify-end">
            <v-btn color="cancel" text @click="cancelFilters">閉じる</v-btn>
            <v-btn color="primary" text @click="applyFilters">適用する</v-btn>
          </v-card-actions>
        </v-sheet>
      </div>
    </v-expand-transition>

    <v-data-table
      class="shades transparent"
      :headers="headers"
      :items="filteredDynamicLists"
      :items-per-page="itemsPerPage"
      :page="page"
      :server-items-length="total"
      :loading="isLoading"
      :footer-props="footerProps"
      @update:page="updatePage($event), fetchItems()"
      @update:items-per-page="updateItemsPerPage($event), fetchItems()"
    >
      <template #[`header.check`]>
        <v-simple-checkbox
          :indeterminate="isIndeterminate"
          :value="isAllChecked"
          @input="handleClickAllCheck"
        />
      </template>
      <template #item="{ item }">
        <tr
          :class="{
            'pointer-cursor': item.total !== 0,
            disabled: !item.is_query_ready,
          }"
          @click="item.total !== 0 ? navigate(item.id) : null"
        >
          <td
            :style="{
              padding: '20px 16px !important',
            }"
          >
            <v-simple-checkbox
              v-if="item.is_query_ready"
              :value="
                !!selectedDynamicLists.find((list) => list.id === item.id)
              "
              @input="handleCheckDynamicLists(item, $event)"
            />
          </td>
          <td
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
            }"
          >
            <div class="font-bold d-flex flex-row align-start">
              <div
                :class="
                  newJudge(item.created_at, item.updated_at, item.total)
                    ? 'new-label'
                    : 'fake-label'
                "
              >
                NEW
              </div>
              <div style="color: black">
                {{ item.name }}
              </div>
            </div>
          </td>
          <td
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
              textAlign: 'center',
            }"
          >
            {{ item.total }}
          </td>
          <td
            class="description-text"
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
            }"
          >
            {{ item.description }}
          </td>
          <td
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
            }"
          >
            <div>{{ formatToDate(item.updated_at) }}</div>
            <div>
              <v-chip v-if="!item.is_query_ready" class="chip" outlined small
                >作成中</v-chip
              >
              <v-chip
                v-else-if="item.suspended_at !== null"
                class="chip"
                color="error"
                small
                >更新中止</v-chip
              >
              <v-chip v-else color="primary" class="chip" small
                >作成済み</v-chip
              >
            </div>
          </td>
          <td
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
            }"
          >
            {{ formatToDate(item.created_at) }}
          </td>
          <td
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
            }"
          >
            {{ getFullName(item.created_user, 'ケミカン運営') }}
          </td>
        </tr>
      </template>
      <template #footer.page-text>
        <v-select
          label="ページ選択"
          :items="pageSelectItems"
          :value="page"
          @input="updatePage"
        />
      </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { FormItem } from '@/interfaces/lib/model';
import { DateTime } from 'luxon';
import { PropType, computed, ref } from 'vue';
import { CreatedUser } from '@/interfaces/api/general/user';
import { getFullName } from '@/utils/string';
import { formatToDate } from '@/lib/formatter';
import router from '@/router';

export interface DynamicList {
  name: string;
  description: string;
  created_user?: CreatedUser;
  total: number;
  updated_at: string;
  suspended_at: string | null;
  is_query_ready: boolean;
  id: number;
  created_at: string;
}

interface Department {
  uuid: string;
  name: string;
  companyId: string;
  createdAt: string;
  updatedAt: string;
  deletedAt: string;
}

const props = defineProps({
  dynamicLists: {
    type: Array as PropType<Array<DynamicList>>,
    default: () => [],
  },
  total: {
    type: Number,
    default: 1,
  },
  page: {
    type: Number,
    default: 1,
  },
  itemsPerPage: {
    type: Number,
    default: 50,
  },
  isLoading: {
    type: Boolean,
    default: false,
  },
  selectedDynamicLists: {
    type: Array as PropType<DynamicList[]>,
    default: () => [],
  },
});

const emits = defineEmits<{
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
  (e: 'fetchItems'): void;
  (e: 'updateSelectedDynamicLists', lists: DynamicList[]): void;
}>();

const filterCriteria = ref({
  listName: '',
  summary: '',
  updatedStartDate: null,
  updatedEndDate: null,
  createdStartDate: null,
  createdEndDate: null,
  status: '',
  creator: '',
  tags: [],
  departments: [] as Department[],
});

const filterCriteriaTemp = ref({
  listName: '',
  summary: '',
  updatedStartDate: null,
  updatedEndDate: null,
  createdStartDate: null,
  createdEndDate: null,
  status: '',
  creator: '',
  tags: [],
  departments: [] as Department[],
});

// const searchDepartmentText = ref<string>('');
const isFilterPanelVisible = ref(false);

const menuUpdatedStartDate = ref(false);
const menuUpdatedEndDate = ref(false);
const menuCreatedStartDate = ref(false);
const menuCreatedEndDate = ref(false);

const removeFilter = (key) => {
  filterCriteria.value[key] = key.includes('Date') ? null : '';
  filterCriteriaTemp.value[key] = key.includes('Date') ? null : '';
  applyFilters();
};

const removeDepartmentFilter = (uuid: string) => {
  filterCriteria.value.departments = filterCriteria.value.departments.filter(
    (department) => department.uuid !== uuid
  );
  filterCriteriaTemp.value.departments =
    filterCriteriaTemp.value.departments.filter(
      (department) => department.uuid !== uuid
    );
  applyFilters();
};

const toggleFilterPane = () => {
  isFilterPanelVisible.value = !isFilterPanelVisible.value;
};

const cancelFilters = () => {
  isFilterPanelVisible.value = false;
};

const applyFilters = () => {
  filterCriteria.value = { ...filterCriteriaTemp.value };
  filteredDynamicLists;
};

const resetFilters = () => {
  filterCriteria.value = {
    listName: '',
    summary: '',
    updatedStartDate: null,
    updatedEndDate: null,
    createdStartDate: null,
    createdEndDate: null,
    status: '',
    creator: '',
    tags: [],
    departments: [],
  };
  filterCriteriaTemp.value = { ...filterCriteria.value };
  applyFilters();
};

// const filteredDepartments = computed(() => {
//   if (searchDepartmentText.value === '') {
//     return selectableDepartments.value;
//   }
//   return selectableDepartments.value.filter((item) => {
//     const departmentName = `${item.name}`.toLowerCase();
//     return departmentName.includes(searchDepartmentText.value.toLowerCase());
//   });
// });

const filteredDynamicLists = computed(() => {
  return props.dynamicLists.filter((item) => {
    const matchesListName = filterCriteria.value.listName
      ? item.name
          .toLowerCase()
          .includes(filterCriteria.value.listName.toLowerCase())
      : true;
    const matchesSummary = filterCriteria.value.summary
      ? item.description
          .toLowerCase()
          .includes(filterCriteria.value.summary.toLowerCase())
      : true;
    const matchesUpdatedDate =
      (!filterCriteria.value.updatedStartDate ||
        DateTime.fromISO(item.updated_at) >=
          DateTime.fromISO(filterCriteria.value.updatedStartDate)) &&
      (!filterCriteria.value.updatedEndDate ||
        DateTime.fromISO(item.updated_at) <=
          DateTime.fromISO(filterCriteria.value.updatedEndDate));
    const matchesCreatedDate =
      (!filterCriteria.value.createdStartDate ||
        DateTime.fromISO(item.created_at) >=
          DateTime.fromISO(filterCriteria.value.createdStartDate)) &&
      (!filterCriteria.value.createdEndDate ||
        DateTime.fromISO(item.created_at) <=
          DateTime.fromISO(filterCriteria.value.createdEndDate));
    // const matchesStatus = filterCriteria.value.status
    //   ? item.status === filterCriteria.value.status
    //   : true;
    const matchesCreator = filterCriteria.value.creator
      ? `${item.created_user?.first_name} ${item.created_user?.middle_name} ${item.created_user?.last_name}`
          .toLowerCase()
          .includes(filterCriteria.value.creator.toLowerCase())
      : true;
    // const matchesTags = filterCriteria.value.tags.length
    //   ? filterCriteria.value.tags.some((tag) => item.tags.includes(tag))
    //   : true;

    return (
      matchesListName &&
      matchesSummary &&
      matchesUpdatedDate &&
      matchesCreatedDate &&
      // matchesStatus &&
      // matchesTags &&
      matchesCreator
    );
  });
});

const hasFilterCriteria = computed(() => {
  return (
    filterCriteria.value.listName ||
    filterCriteria.value.summary ||
    filterCriteria.value.updatedStartDate ||
    filterCriteria.value.updatedEndDate ||
    filterCriteria.value.createdStartDate ||
    filterCriteria.value.createdEndDate ||
    // filterCriteria.value.status ||
    filterCriteria.value.creator ||
    // filterCriteria.value.tags.length > 0 ||
    filterCriteria.value.departments.length > 0
  );
});

const isAllChecked = computed(() => {
  if (
    !props.dynamicLists ||
    props.dynamicLists.length === 0 ||
    !props.selectedDynamicLists
  ) {
    return false;
  }
  return (
    props.selectedDynamicLists.length ===
    props.dynamicLists.filter((item) => item.is_query_ready).length
  );
});

const isIndeterminate = computed(() => {
  if (!props.dynamicLists || !props.selectedDynamicLists) {
    return false;
  }
  return (
    props.selectedDynamicLists.length > 0 &&
    props.selectedDynamicLists.length <
      props.dynamicLists.filter((item) => item.is_query_ready).length
  );
});

const handleClickAllCheck = (checked: boolean) => {
  if (checked) {
    emits(
      'updateSelectedDynamicLists',
      props.dynamicLists.filter((item) => item.is_query_ready)
    );
    return;
  }
  emits('updateSelectedDynamicLists', []);
};

const handleCheckDynamicLists = (item: DynamicList, checked: boolean) => {
  const newValue = checked
    ? [...props.selectedDynamicLists, item]
    : props.selectedDynamicLists.filter((list) => list.id !== item.id);
  emits('updateSelectedDynamicLists', newValue);
};

const updatePage = (e: number) => {
  emits('update:page', e);
};

const updateItemsPerPage = (e: number) => {
  emits('update:itemsPerPage', e);
};

const fetchItems = () => {
  emits('fetchItems');
};

const headers = [
  { text: '', value: 'check', sortable: false, width: '30px' },
  {
    text: 'リスト名',
    sortable: false,
    value: 'name',
    width: '200px',
  },
  { text: '対象SDS', value: 'total', width: '65px' },
  { text: '概要', value: 'description', width: '400px' },
  { text: '最終更新日', value: 'updated_at', width: '100px' },
  { text: '作成日', value: 'created_at', width: '100px' },
  { text: '作成者', value: 'created_user', width: '90px' },
];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
  'items-per-page-text': '行/ページ:',
};

const newJudge = (
  createdAt: string | undefined,
  updatedAt: string | undefined,
  total: number
): boolean => {
  if (total === 0) {
    return false;
  }
  const referenceDate = updatedAt || createdAt;
  if (!referenceDate) {
    return false;
  }
  const daysDiff = DateTime.fromISO(referenceDate).diffNow('days').days;
  return daysDiff >= -14;
};

const navigate = (id) => {
  router.push({
    name: 'sdsDynamicListResult',
    params: { id: id },
  });
};

const pageSelectItems = computed((): Array<FormItem> => {
  return [...Array(Math.ceil(props.total / props.itemsPerPage)).keys()].map(
    (i) => {
      return {
        value: i + 1,
        text: `${i + 1} / ${Math.ceil(
          props.total / props.itemsPerPage
        )} (全${props.total.toLocaleString()}件中)`,
      };
    }
  );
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
::v-deep .v-data-table__wrapper tbody tr td {
  padding: 10px !important;
}
.fake-label {
  color: transparent;
  background-color: transparent;
  padding: 1px 5px;
  border-radius: 5px;
}
::v-deep .description-text {
  white-space: pre-line !important;
}
::v-deep .v-data-table__wrapper tbody tr td {
  vertical-align: top; // 上詰めに設定
  margin: 20px !important;
}
::v-deep .v-data-table__wrapper tbody .pointer-cursor {
  cursor: pointer;
}
.chip {
  width: 98px;
  text-align: center;
  ::v-deep(.v-chip__content) {
    margin: 0 auto;
  }
}
.disabled {
  background-color: rgb(0 0 0 / 0.04);
}

.pt-2 {
  padding-top: 6px;
}

.pl-3 {
  padding-left: 12px;
}

.pr-1 {
  padding-right: 4px;
}

.input-height {
  height: 45px;
}

.label-bold span {
  font-size: 14px;
  font-weight: bold;
}
</style>
