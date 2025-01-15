<template>
  <div>
    <v-main class="d-flex flex-row fill-height pt-0">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row align-center">
          <div class="text-left my-1 text-subtitle-1">
            <v-icon color="info">mdi-information</v-icon>
            {{ $t(sharedMessages.listCheckComplete) }}：{{ lastCount }}件/{{
              uploadedTotal
            }}件、{{ $t(sharedMessages.nextUpdateDate) }}：{{
              nextUpdateDate()
            }}
            <ul class="checklist-info">
              <li>
                {{ $t(sharedMessages.sdsTotalRegistered) }}
              </li>
              <li>{{ $t(sharedMessages.checkFrequency) }}</li>
              <li v-if="locale !== 'ja-JP'">
                <b> Checklist data is currently available in Japanese only. </b>
              </li>
            </ul>
          </div>
          <v-spacer></v-spacer>
          <template v-if="isFeatureActive(COMPANY_FEATURES.CREATE_CHECKLIST)">
            <v-tooltip bottom>
              <template #activator="tooltipActivator">
                <v-btn
                  :disabled="!hasPermission(P.CHECK_LIST_REQUEST)"
                  class="ml-5 custom-form-item primary--text"
                  outlined
                  v-bind="{ ...tooltipActivator.attrs }"
                  v-on="{ ...tooltipActivator.on }"
                  @click="showListCreateDialog"
                >
                  <v-icon left>mdi-plus</v-icon>
                  {{ $t(m.createList) }}
                </v-btn>
              </template>
              <span>
                {{ $t(m.createChecklist) }}
              </span>
            </v-tooltip>
          </template>
          <template v-else>
            <v-tooltip bottom close-delay="1000">
              <template #activator="tooltipActivator">
                <span
                  v-bind="{ ...tooltipActivator.attrs }"
                  v-on="{ ...tooltipActivator.on }"
                >
                  <v-btn
                    disabled
                    class="ml-5 custom-form-item primary--text"
                    outlined
                  >
                    <v-icon left>mdi-plus</v-icon>
                    {{ $t(m.createList) }}
                  </v-btn>
                </span>
              </template>
              <div class="text-pre-line">
                {{ generateInactiveMessage('チェックリストカスタマイズ') }}
              </div>
            </v-tooltip>
          </template>

          <v-btn
            outlined
            class="ml-5 custom-form-item primary--text"
            @click="toggleFilterPanel"
          >
            <v-icon left>mdi-filter</v-icon>
            {{ $t(sharedMessages.filter) }}
          </v-btn>
        </div>
        <div class="d-flex flex-row fill-height">
          <div class="sds-list-table mr-2 col-12">
            <DynamicListTable
              class="mt-2"
              :items-per-page.sync="limit"
              :page.sync="page"
              :total="total"
              :dynamic-lists.sync="dynamicLists"
              :is-loading="isLoadingSdses"
              :selected-dynamic-lists="selectedDynamicLists"
              :is-filter-panel-visible.sync="isFilterPanelVisible"
              :sort-state="sortState"
              :toggle-sort="toggleSort"
              @fetchItems="fetchDynamicLists()"
              @updateSelectedDynamicLists="updateSelectedDynamicLists"
              @cancelFilters="handleCancelFilters"
            />
          </div>
        </div>
      </div>
      <DynamicListBottomSheet
        :selected-dynamic-lists="selectedDynamicLists"
        @resume="resumeDynamicLists"
        @suspend="suspendDynamicLists"
      />
    </v-main>
    <ListCreateDialog
      v-model="isListCreateDialogVisible"
      :company="company"
      @created="fetchDynamicLists"
    />
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref, toRaw, computed } from 'vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import { defineMessages } from '@/lib/i18n';

import { Company } from '@/interfaces/vuex/company';
import { DynamicList } from '@/interfaces/model/general/dynamicList';
import { StatusId } from '@/lib/enum';
import { store } from '@/store/index';
import {
  dispatchGetCompanySdsesCount,
  dispatchGetDynamicLists,
  dispatchResumeDynamicLists,
  dispatchSuspendDynamicLists,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import { readUserLocale } from '@/store/main/getters';
import DynamicListTable from '@/views/pages/dynamicList/DynamicListTable.vue';
import ListCreateDialog from '@/views/pages/dynamicList/ListCreateDialog.vue';
import DynamicListBottomSheet from '@/views/pages/dynamicList/DynamicListBottomSheet.vue';
import { SortState } from '@/composables/useSds';
import sharedMessages from '@/lib/shared-messages';

const locale = computed(() => readUserLocale(store));

const m = defineMessages({
  createList: 'リスト作成',
  createChecklist: 'チェックリストを作成する',
});

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const { isFeatureActive, COMPANY_FEATURES, generateInactiveMessage } =
  useCompanyFeatureComposable();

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

const sortState = ref<SortState>({
  updated_at: 'none',
  created_at: 'none',
});

const lastCount = ref<number>(0);
const total = ref<number>(0);
const uploadedTotal = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(50);
const isLoadingSdses = ref<boolean>(false);

const dynamicLists = ref<Array<DynamicList>>([]);
const company = ref<Company>({ ...readCompany(store) });
const uploadingToCompletedStatusIdList = ref<Array<number>>([
  ...StatusId.uploadingToCompletedValues(),
]);
const isListCreateDialogVisible = ref(false);

const selectedDynamicLists = ref<DynamicList[]>([]);
const isFilterPanelVisible = ref(false);

const updateSelectedDynamicLists = (lists: DynamicList[]) => {
  selectedDynamicLists.value = [...lists];
};

const fetchCompanySdsesCountWithAll = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: store.state.main.company.uuid,
    data: {
      keyword_list: [],
      status_id_list: uploadingToCompletedStatusIdList.value,
    },
  });
  if (res) {
    uploadedTotal.value = res.data.total;
  }
};

const fetchDynamicLists = async () => {
  dynamicLists.value.splice(0);

  const res = await dispatchGetDynamicLists(store, {
    page: page.value - 1,
    limit: limit.value,
    showAll: true,
  });
  if (res && res.data) {
    total.value = res.data.total;
    dynamicLists.value = [...res.data.items];
    lastCount.value = dynamicLists.value[0].last_count;
  }
};

const showListCreateDialog = () => {
  isListCreateDialogVisible.value = true;
};

const resumeDynamicLists = async () => {
  await dispatchResumeDynamicLists(store, {
    dynamicListIds: selectedDynamicLists.value.map((list) => list.id),
  });
  await fetchDynamicLists();
};

const suspendDynamicLists = async () => {
  await dispatchSuspendDynamicLists(store, {
    dynamicListIds: selectedDynamicLists.value.map((list) => list.id),
  });
  await fetchDynamicLists();
};

const toggleFilterPanel = () => {
  isFilterPanelVisible.value = !isFilterPanelVisible.value;
};

const handleCancelFilters = () => {
  isFilterPanelVisible.value = false;
};

const applySort = () => {
  const sortColumn = Object.keys(sortState.value).find(
    (key) => sortState.value[key] !== 'none'
  );
  if (!sortColumn) return;

  const sortOrder = sortState.value[sortColumn];

  if (sortColumn && sortOrder !== 'none') {
    dynamicLists.value = dynamicLists.value.slice().sort((a, b) => {
      const valueA = new Date(toRaw(a)[sortColumn]);
      const valueB = new Date(toRaw(b)[sortColumn]);

      if (sortOrder === 'asc') {
        return valueA > valueB ? 1 : -1;
      } else if (sortOrder === 'desc') {
        return valueA < valueB ? 1 : -1;
      }
      return 0;
    });
  }
};

const toggleSort = (column: string): void => {
  isLoadingSdses.value = true;

  try {
    sortState.value[column] =
      sortState.value[column] === 'asc' ? 'desc' : 'asc';

    Object.keys(sortState.value).forEach((key) => {
      if (key !== column) {
        sortState.value[key] = 'none';
      }
    });

    applySort();
  } catch (error) {
    console.error('ソート処理中にエラーが発生しました:', error);
  } finally {
    setTimeout(() => {
      isLoadingSdses.value = false;
    }, 500);
  }
};

onMounted(async (): Promise<void> => {
  await fetchDynamicLists();
  await fetchCompanySdsesCountWithAll();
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
.custom-disabled ::v-deep .v-input__slot {
  opacity: 0.5;
  background-color: #e0e0e0;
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
