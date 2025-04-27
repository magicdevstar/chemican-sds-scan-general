<template>
  <div>
    <CheckListFilterPanel
      :dynamic-lists="dynamicLists"
      :is-filter-panel-visible="isFilterPanelVisible"
      @update:filteredDynamicLists="updateFilteredDynamicLists"
      @cancelFilters="handleCancelFilters"
    />
    <SdsTablePseudoScrollBar :is-loading="isLoading" />
    <v-data-table
      class="shades transparent"
      :headers="headers"
      :items="filteredDynamicLists"
      :items-per-page="itemsPerPage"
      :page="page"
      :server-items-length="total"
      :loading="isLoading"
      :footer-props="footerProps"
      :no-data-text="$t(sharedMessages.noDataText)"
      @update:page="updatePage($event), fetchItems()"
      @update:items-per-page="updateItemsPerPage($event), fetchItems()"
    >
      <template #[`header.check`]>
        <v-simple-checkbox
          :indeterminate="isIndeterminate"
          :value="isAllChecked"
          :disabled="!isFeatureActive(COMPANY_FEATURES.CREATE_CHECKLIST)"
          @input="handleClickAllCheck"
        />
      </template>

      <template #[`header.updated_at`]="{ header }">
        <span class="action-icon" @click="toggleSort(header.value)">
          {{ header.text }}
          <v-icon v-if="sortState.updated_at === 'asc'" small
            >mdi-arrow-up</v-icon
          >
          <v-icon v-if="sortState.updated_at === 'desc'" small
            >mdi-arrow-down</v-icon
          >
          <v-icon v-if="sortState.updated_at === 'none'" small
            >mdi-arrow-up-down</v-icon
          >
        </span>
      </template>

      <template #[`header.created_at`]="{ header }">
        <span class="action-icon" @click="toggleSort(header.value)">
          {{ header.text }}
          <v-icon v-if="sortState.created_at === 'asc'" small
            >mdi-arrow-up</v-icon
          >
          <v-icon v-if="sortState.created_at === 'desc'" small
            >mdi-arrow-down</v-icon
          >
          <v-icon v-if="sortState.created_at === 'none'" small
            >mdi-arrow-up-down</v-icon
          >
        </span>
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
              v-if="
                item.is_query_ready &&
                (isFeatureActive(COMPANY_FEATURES.CREATE_CHECKLIST) ||
                  EXCLUDE_CHECKLISTS.includes(item.name))
              "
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
              <div v-if="item.is_new" class="new-label">
                {{ $t(m.newLabel) }}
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
              fontSize: '13px',
              lineHeight: '16px',
            }"
          >
            {{ item.total }}
            <div
              v-if="item.new_sds_count"
              class="primary--text text-caption"
              :style="{ lineHeight: '16px' }"
            >
              {{ $t(sharedMessages.newAddition) }}
              <br />
              ({{ item.new_sds_count }})
            </div>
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
            {{ formatToDate(item.version_updated_at || item.created_at) }}
            <div v-if="isWithinTwoWeeks(item.version_updated_at)">
              <v-chip text-color="white" color="orange" small>{{
                $t(m.subjectToRenewal)
              }}</v-chip>
            </div>
          </td>
          <td
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
            }"
          >
            <div>{{ formatToDate(item.updated_at) }}</div>
            <div>
              <v-chip v-if="!item.is_query_ready" class="chip" outlined small>{{
                $t(sharedMessages.statusInPreparation)
              }}</v-chip>
              <v-chip
                v-else-if="item.suspended_at !== null"
                class="chip"
                color="error"
                small
                >{{ $t(sharedMessages.statusUpdateSuspended) }}</v-chip
              >
              <v-chip v-else color="primary" class="chip" small>{{
                $t(sharedMessages.statusCreated)
              }}</v-chip>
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
            {{ getFullName(item.created_user, $t(sharedMessages.defaultUser)) }}
          </td>
        </tr>
      </template>
      <template #footer.page-text>
        <v-select
          :label="$t(sharedMessages.pageSelect)"
          :items="pageSelectItems"
          :value="page"
          @input="updatePage"
        />
      </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { defineMessages } from '@/lib/i18n';
import { FormItem } from '@/interfaces/lib/model';
import { PropType, computed, ref, onMounted, watch } from 'vue';
import { CreatedUser } from '@/interfaces/api/general/user';
import { getFullName } from '@/utils/string';
import { formatToDate } from '@/utils/datetime';
import router from '@/router';
import CheckListFilterPanel from '@/views/pages/dynamicList/CheckListFilterPanel.vue';
import SdsTablePseudoScrollBar from '@/views/dashboard/SdsTablePseudoScrollBar.vue';
import { SortState } from '@/composables/useSds';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  newLabel: 'NEW',
  extractionConditionUpdateDate: '抽出条件更新日',
  subjectToRenewal: '条件更新あり',
});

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
  version_updated_at: string;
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
  sortState: {
    type: Object as PropType<SortState>,
    default: () => ({
      updated_at: 'none',
      created_at: 'none',
    }),
  },
  toggleSort: {
    type: Function as PropType<(column: string) => void>,
    required: true,
  },
});

const totalLength = ref<number>(props.total);

const emits = defineEmits<{
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
  (e: 'fetchItems'): void;
  (e: 'updateSelectedDynamicLists', lists: DynamicList[]): void;
  (e: 'cancelFilters'): void;
  (e: 'update:isFilterPanelVisible', isVisible: boolean): void;
}>();

const filteredDynamicLists = ref<DynamicList[]>([...props.dynamicLists]);
const updateFilteredDynamicLists = (dynamicLists) => {
  filteredDynamicLists.value = dynamicLists;
  isFilterPanelVisible.value = false;
  emits('update:isFilterPanelVisible', false);
  totalLength.value = dynamicLists.value.length;
};
const { isFeatureActive, COMPANY_FEATURES, EXCLUDE_CHECKLISTS } =
  useCompanyFeatureComposable();

watch(
  () => props.isFilterPanelVisible,
  (newVal) => {
    isFilterPanelVisible.value = newVal;
  }
);

const isFilterPanelVisible = ref(props.isFilterPanelVisible);
const handleCancelFilters = (isVisible: boolean) => {
  isFilterPanelVisible.value = isVisible;
  emits('update:isFilterPanelVisible', isVisible);
};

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
    text: $t(sharedMessages.listName),
    sortable: false,
    value: 'name',
    width: '200px',
  },
  {
    text: $t(sharedMessages.targetSDS),
    value: 'total',
    sortable: false,
    width: '65px',
  },
  {
    text: $t(sharedMessages.summary),
    value: 'description',
    sortable: false,
    width: '400px',
  },
  {
    text: $t(m.extractionConditionUpdateDate),
    value: 'description',
    sortable: false,
    width: '120px',
  },
  {
    text: $t(sharedMessages.lastUpdatedDate),
    value: 'updated_at',
    sortable: false,
    width: '100px',
  },
  {
    text: $t(sharedMessages.creationDate),
    value: 'created_at',
    sortable: false,
    width: '100px',
  },
  {
    text: $t(sharedMessages.creator),
    value: 'created_user',
    sortable: false,
    width: '90px',
  },
];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
  'items-per-page-text': $t(sharedMessages.itemsPerPageText),
};

const navigate = (id) => {
  router.push({
    name: 'sdsDynamicListResult',
    params: { id: id },
  });
};

const pageSelectItems = computed((): Array<FormItem> => {
  return [
    ...Array(Math.ceil(totalLength.value / props.itemsPerPage)).keys(),
  ].map((i) => {
    return {
      value: i + 1,
      text: `${i + 1} / ${Math.ceil(
        totalLength.value / props.itemsPerPage
      )} (${$t(sharedMessages.totalItems, {
        total: totalLength.value.toLocaleString(),
      })})`,
    };
  });
});

const isWithinTwoWeeks = (date: string) => {
  const currentDate = new Date();
  const jstOffset = 9 * 60; // 日本はUTC+9時間
  currentDate.setMinutes(
    currentDate.getMinutes() + currentDate.getTimezoneOffset() + jstOffset
  );

  const targetDate = new Date(date);
  targetDate.setMinutes(
    targetDate.getMinutes() + targetDate.getTimezoneOffset() + jstOffset
  );

  // 2週間（14日）以内かどうかを比較
  const timeDifference = currentDate.getTime() - targetDate.getTime();
  const twoWeeksInMs = 14 * 24 * 60 * 60 * 1000;

  return timeDifference <= twoWeeksInMs && timeDifference >= 0;
};

watch(
  () => props.dynamicLists,
  (newValue) => {
    if (newValue && newValue.length > 0) {
      filteredDynamicLists.value = [...newValue];
    }
  },
  { immediate: true }
);
onMounted(() => {
  if (props.dynamicLists && props.dynamicLists.length > 0) {
    filteredDynamicLists.value = [...props.dynamicLists];
  }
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

.action-icon {
  cursor: pointer;
}
</style>
