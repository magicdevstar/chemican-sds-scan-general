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

            <div
              v-if="
                filterCriteria.updatedStartDate || filterCriteria.updatedEndDate
              "
              style="display: flex; align-items: center"
            >
              最終更新日:
              <div v-if="filterCriteria.updatedStartDate">
                <v-chip
                  close
                  small
                  class="mr-2"
                  @click:close="removeFilter('updatedStartDate')"
                >
                  {{ '開始:' + formatToDate(filterCriteria.updatedStartDate) }}
                </v-chip>
              </div>

              <div v-if="filterCriteria.updatedEndDate">
                <v-chip
                  close
                  small
                  class="mr-2"
                  @click:close="removeFilter('updatedEndDate')"
                >
                  {{ '終了:' + formatToDate(filterCriteria.updatedEndDate) }}
                </v-chip>
              </div>
            </div>

            <div
              v-if="
                filterCriteria.createdStartDate || filterCriteria.createdEndDate
              "
              style="display: flex; align-items: center"
            >
              作成日:
              <div v-if="filterCriteria.createdStartDate">
                <v-chip
                  close
                  small
                  class="mr-2"
                  @click:close="removeFilter('createdStartDate')"
                >
                  {{ '開始:' + formatToDate(filterCriteria.createdStartDate) }}
                </v-chip>
              </div>

              <div v-if="filterCriteria.createdEndDate">
                <v-chip
                  close
                  small
                  class="mr-2"
                  @click:close="removeFilter('createdEndDate')"
                >
                  {{ '終了:' + formatToDate(filterCriteria.createdEndDate) }}
                </v-chip>
              </div>
            </div>

            <div v-if="filterCriteria.status && filterCriteria.status.length">
              ステータス:
              <v-chip
                v-for="(status, index) in filterCriteria.status"
                :key="index"
                close
                small
                class="mr-2"
                @click:close="removeArrayFilterItem('status', status)"
              >
                {{ status }}
              </v-chip>
            </div>

            <div v-if="filterCriteria.creator && filterCriteria.creator.length">
              作成者:
              <v-chip
                v-for="(creator, index) in filterCriteria.creator"
                :key="index"
                close
                small
                class="mr-2"
                @click:close="removeArrayFilterItem('creator', creator)"
              >
                {{ creator === '' ? 'ケミカン運営' : creator }}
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
                        locale="ja-jp"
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
                        locale="ja-jp"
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
                        locale="ja-jp"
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
                        locale="ja-jp"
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
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';
import { formatToDate } from '@/lib/formatter';
import { PropType } from 'vue';
import { DynamicList } from '@/views/components/views/dashboard/DynamicListTable.vue';
import { getFullName } from '@/utils/string';
import { DateTime } from 'luxon';

const props = defineProps({
  dynamicLists: {
    type: Array as PropType<DynamicList[]>,
    required: true,
  },
  isFilterPanelVisible: {
    type: Boolean,
    required: true,
  },
});

const emits = defineEmits(['cancelFilters', 'update:filteredDynamicLists']);

const menuUpdatedStartDate = ref(false);
const menuUpdatedEndDate = ref(false);
const menuCreatedStartDate = ref(false);
const menuCreatedEndDate = ref(false);
const searchStatusText = ref('');
const searchCreatorText = ref('');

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

const statusOptions = ['作成中', '更新中止', '作成済み'];

const filteredStatusOptions = computed(() => {
  return statusOptions.filter((option) =>
    option.toLowerCase().includes(searchStatusText.value.toLowerCase())
  );
});

const filteredCreatorOptions = computed(() => {
  return props.dynamicLists
    .map((list) => ({
      text: getFullName(list.created_user, 'ケミカン運営'),
      value: getFullName(list.created_user),
    }))
    .filter((option) =>
      option.text.toLowerCase().includes(searchCreatorText.value.toLowerCase())
    );
});

const removeFilter = (key) => {
  filterCriteria.value[key] = key.includes('Date') ? null : '';
  filterCriteriaTemp.value[key] = key.includes('Date') ? null : '';
  applyFilters();
};

const removeArrayFilterItem = (key: string, value: string | number) => {
  if (Array.isArray(filterCriteria.value[key])) {
    // `key` が配列の場合
    filterCriteria.value[key] = filterCriteria.value[key].filter(
      (item) => item !== value
    );
    filterCriteriaTemp.value[key] = filterCriteriaTemp.value[key].filter(
      (item) => item !== value
    );
  } else {
    // `key` が配列でない場合はリセット
    filterCriteria.value[key] = '';
    filterCriteriaTemp.value[key] = '';
  }
  applyFilters();
};

const cancelFilters = () => {
  emits('cancelFilters', false);
};

const applyFilters = () => {
  filterCriteria.value = { ...filterCriteriaTemp.value };
  const value = filteredDynamicLists;
  emits('update:filteredDynamicLists', value);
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
  return !!(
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
</script>

<style lang="scss" scoped>
.filter-pane {
  margin-bottom: 20px;
}
.input-height {
  height: 45px;
}
.chip-container {
  display: flex;
  flex-direction: column;
}
</style>
