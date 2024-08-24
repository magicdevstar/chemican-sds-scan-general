<template>
  <div>
    <div
      v-if="hasFilterCriteria"
      style="display: flex; justify-content: space-between"
    >
      <div class="py-2 pl-4">
        <div class="d-flex flex-column justify-content-start">
          <span v-if="hasFilterCriteria" class="mr-2 mb-1 body-2"
            >現在の検索条件 :</span
          >
          <div class="d-flex align-left justify-content-start chip-container">
            <div v-if="filterCriteria.listName">
              リスト名:
              <v-chip
                close
                small
                class="mr-2"
                @click:close="removeFilter('listName')"
              >
                {{ filterCriteria.listName }}
              </v-chip>
            </div>

            <div v-if="filterCriteria.summary">
              概要:
              <v-chip
                close
                small
                class="mr-2"
                @click:close="removeFilter('summary')"
              >
                {{ filterCriteria.summary }}
              </v-chip>
            </div>

            <div v-if="filterCriteria.updatedStartDate">
              最終更新日開始:
              <v-chip
                close
                small
                class="mr-2"
                @click:close="removeFilter('updatedStartDate')"
              >
                {{ formatToDate(filterCriteria.updatedStartDate) }}
              </v-chip>
            </div>

            <div v-if="filterCriteria.updatedEndDate">
              最終更新日終了:
              <v-chip
                close
                small
                class="mr-2"
                @click:close="removeFilter('updatedEndDate')"
              >
                {{ formatToDate(filterCriteria.updatedEndDate) }}
              </v-chip>
            </div>

            <div v-if="filterCriteria.createdStartDate">
              作成日開始:
              <v-chip
                close
                small
                class="mr-2"
                @click:close="removeFilter('createdStartDate')"
              >
                {{ formatToDate(filterCriteria.createdStartDate) }}
              </v-chip>
            </div>

            <div v-if="filterCriteria.createdEndDate">
              作成日終了:
              <v-chip
                close
                small
                class="mr-2"
                @click:close="removeFilter('createdEndDate')"
              >
                {{ formatToDate(filterCriteria.createdEndDate) }}
              </v-chip>
            </div>

            <div v-if="filterCriteria.status && filterCriteria.status.length">
              ステータス:
              <v-chip
                close
                small
                class="mr-2"
                @click:close="removeFilter('status')"
              >
                {{ filterCriteria.status }}
              </v-chip>
            </div>

            <div v-if="filterCriteria.creator && filterCriteria.creator.length">
              作成者:
              <v-chip
                close
                small
                class="mr-2"
                @click:close="removeFilter('creator')"
              >
                {{ filterCriteria.creator }}
              </v-chip>
            </div>
          </div>
        </div>
      </div>
      <v-btn
        v-if="hasFilterCriteria"
        class="text-decoration-underline"
        text
        @click="resetFilters"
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
                      <template #activator="{ on, attrs }">
                        <v-text-field
                          v-model="filterCriteriaTemp.updatedStartDate"
                          append-icon="mdi-calendar"
                          readonly
                          outlined
                          dense
                          class="mt-0"
                          v-bind="attrs"
                          @click:append="menuUpdatedStartDate = true"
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
                      <template #activator="{ on, attrs }">
                        <v-text-field
                          v-model="filterCriteriaTemp.updatedEndDate"
                          append-icon="mdi-calendar"
                          readonly
                          outlined
                          dense
                          class="mt-0"
                          v-bind="attrs"
                          @click:append="menuUpdatedEndDate = true"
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
                      <template #activator="{ on, attrs }">
                        <v-text-field
                          v-model="filterCriteriaTemp.createdStartDate"
                          append-icon="mdi-calendar"
                          readonly
                          outlined
                          dense
                          class="mt-0"
                          v-bind="attrs"
                          @click:append="menuCreatedStartDate = true"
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
                      <template #activator="{ on, attrs }">
                        <v-text-field
                          v-model="filterCriteriaTemp.createdEndDate"
                          append-icon="mdi-calendar"
                          readonly
                          outlined
                          dense
                          class="mt-0"
                          v-bind="attrs"
                          @click:append="menuCreatedEndDate = true"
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
              <v-col cols="3" class="p-2">
                <span class="subtitle-2">ステータス</span>
                <v-select
                  v-model="filterCriteriaTemp.status"
                  :items="filteredStatusOptions"
                  placeholder="選択してください"
                  multiple
                  class="underline-only-select"
                  :search-input.sync="searchStatusText"
                >
                  <template #prepend-item>
                    <v-text-field
                      v-model="searchStatusText"
                      prepend-inner-icon="mdi-magnify"
                      outlined
                      hide-details
                      class="mr-2 ml-2"
                      dense
                      placeholder="ステータスを検索"
                    ></v-text-field>
                  </template>
                </v-select>
              </v-col>

              <v-col cols="3" class="p-2">
                <span class="subtitle-2">作成者</span>
                <v-select
                  v-model="filterCriteriaTemp.creator"
                  :items="filteredCreatorOptions"
                  placeholder="選択してください"
                  multiple
                  class="underline-only-select"
                  :search-input.sync="searchCreatorText"
                >
                  <template #prepend-item>
                    <v-text-field
                      v-model="searchCreatorText"
                      prepend-inner-icon="mdi-magnify"
                      outlined
                      hide-details
                      class="mr-2 ml-2"
                      dense
                      placeholder="作成者を検索"
                    ></v-text-field>
                  </template>
                </v-select>
              </v-col>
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
      no-data-text="該当するデータがありません"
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
  isFilterPanelVisible: {
    type: Boolean,
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
  (e: 'fetchItems'): void;
  (e: 'updateSelectedDynamicLists', lists: DynamicList[]): void;
  (e: 'cancelFilters'): void;
}>();

const filterCriteria = ref({
  listName: '',
  summary: '',
  updatedStartDate: null,
  updatedEndDate: null,
  createdStartDate: null,
  createdEndDate: null,
  status: [] as string[],
  creator: [] as string[],
});

const filterCriteriaTemp = ref({
  listName: '',
  summary: '',
  updatedStartDate: null,
  updatedEndDate: null,
  createdStartDate: null,
  createdEndDate: null,
  status: [] as string[],
  creator: [] as string[],
});

const menuUpdatedStartDate = ref(false);
const menuUpdatedEndDate = ref(false);
const menuCreatedStartDate = ref(false);
const menuCreatedEndDate = ref(false);
const searchStatusText = ref('');
const searchCreatorText = ref('');

const removeFilter = (key) => {
  filterCriteria.value[key] = key.includes('Date') ? null : '';
  filterCriteriaTemp.value[key] = key.includes('Date') ? null : '';
  applyFilters();
};

const cancelFilters = () => {
  emits('cancelFilters');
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
    status: [],
    creator: [],
  };
  filterCriteriaTemp.value = { ...filterCriteria.value };
  applyFilters();
};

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
        DateTime.fromISO(item.updated_at).startOf('day') >=
          DateTime.fromISO(filterCriteria.value.updatedStartDate).startOf(
            'day'
          )) &&
      (!filterCriteria.value.updatedEndDate ||
        DateTime.fromISO(item.updated_at).startOf('day') <=
          DateTime.fromISO(filterCriteria.value.updatedEndDate).startOf('day'));

    const matchesCreatedDate =
      (!filterCriteria.value.createdStartDate ||
        DateTime.fromISO(item.created_at).startOf('day') >=
          DateTime.fromISO(filterCriteria.value.createdStartDate).startOf(
            'day'
          )) &&
      (!filterCriteria.value.createdEndDate ||
        DateTime.fromISO(item.created_at).startOf('day') <=
          DateTime.fromISO(filterCriteria.value.createdEndDate).startOf('day'));

    const matchesCreator = filterCriteria.value.creator.length
      ? filterCriteria.value.creator.includes(getFullName(item.created_user))
      : true;

    const matchesStatus = filterCriteria.value.status.length
      ? filterCriteria.value.status.includes(
          !item.is_query_ready
            ? '作成中'
            : item.suspended_at !== null
            ? '更新中止'
            : '作成済み'
        )
      : true;

    return (
      matchesListName &&
      matchesSummary &&
      matchesUpdatedDate &&
      matchesCreatedDate &&
      matchesCreator &&
      matchesStatus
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
    filterCriteria.value.creator.length > 0 ||
    filterCriteria.value.status.length > 0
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

const statusOptions = ['作成中', '更新中止', '作成済み'];

const filteredStatusOptions = computed(() => {
  return statusOptions.filter((option) =>
    option.toLowerCase().includes(searchStatusText.value.toLowerCase())
  );
});

const filteredCreatorOptions = computed(() => {
  return props.dynamicLists
    .map((list) => ({
      text: getFullName(list.created_user),
      value: getFullName(list.created_user),
    }))
    .filter((option) =>
      option.text.toLowerCase().includes(searchCreatorText.value.toLowerCase())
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
  padding: 10px !important;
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
  vertical-align: top;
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

.chip-container {
  display: flex;
  flex-direction: column;
}
</style>
