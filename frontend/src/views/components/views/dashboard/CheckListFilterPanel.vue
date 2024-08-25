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
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';
import { formatToDate } from '@/lib/formatter';
import { PropType } from 'vue';
import { DynamicList } from '@/views/components/views/dashboard/DynamicListTable.vue';
import { getFullName } from '@/utils/string';

const props = defineProps({
  dynamicLists: {
    type: Array as PropType<DynamicList[]>,
    required: true,
  },
  filterCriteriaTemp: {
    type: Object as PropType<{
      listName: string;
      summary: string;
      updatedStartDate: string | null;
      updatedEndDate: string | null;
      createdStartDate: string | null;
      createdEndDate: string | null;
      status: string[];
      creator: string[];
    }>,
    required: true,
  },
  filterCriteria: {
    type: Object as PropType<{
      listName: string;
      summary: string;
      updatedStartDate: string | null;
      updatedEndDate: string | null;
      createdStartDate: string | null;
      createdEndDate: string | null;
      status: string[];
      creator: string[];
    }>,
    required: true,
  },
  isFilterPanelVisible: {
    type: Boolean,
    required: true,
  },
  hasFilterCriteria: {
    type: Boolean,
    required: true,
  },
  removeFilter: {
    type: Function as PropType<(key: string) => void>,
    required: true,
  },
  resetFilters: {
    type: Function as PropType<() => void>,
    required: true,
  },
  applyFilters: {
    type: Function as PropType<() => void>,
    required: true,
  },
  cancelFilters: {
    type: Function as PropType<() => void>,
    required: true,
  },
});

const emits = defineEmits([
  'removeFilter',
  'applyFilters',
  'cancelFilters',
  'resetFilters',
]);

const menuUpdatedStartDate = ref(false);
const menuUpdatedEndDate = ref(false);
const menuCreatedStartDate = ref(false);
const menuCreatedEndDate = ref(false);
const searchStatusText = ref('');
const searchCreatorText = ref('');

const removeFilter = (key: string) => {
  emits('removeFilter', key);
};

const resetFilters = () => {
  emits('resetFilters');
};

const applyFilters = () => {
  emits('applyFilters');
};

const cancelFilters = () => {
  emits('cancelFilters');
};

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
.filter-pane {
  margin-bottom: 20px;
}
.input-height {
  height: 45px;
}
</style>
