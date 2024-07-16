<template>
  <div>
    <div id="wrapper2">
      <div id="div2" class="width-scroll"></div>
    </div>
    <v-data-table
      class="shades transparent custom-data-table"
      :headers="headers"
      :items="safetyDataSheets"
      :items-per-page="itemsPerPage"
      ref="dataTable"
      :page="page"
      :server-items-length="total"
      :loading="isLoading"
      hide-default-footer
      @update:page="updatePage($event)"
      @update:items-per-page="updateItemsPerPage($event)"
      fixed-header
    >
      <template #[`header.name`]="{ header }">
        <span class="action-icon" @click="toggleSort(header.value)">
          {{ header.text }}
          <v-icon v-if="sortState.name === 'asc'" small>mdi-arrow-up</v-icon>
          <v-icon v-if="sortState.name === 'desc'" small>mdi-arrow-down</v-icon>
          <v-icon v-if="sortState.name === 'none'" small
            >mdi-arrow-up-down</v-icon
          >
        </span>
      </template>

      <template #[`header.revised_at`]="{ header }">
        <span class="action-icon" @click="toggleSort(header.value)">
          {{ header.text }}
          <v-icon v-if="sortState.revised_at === 'asc'" small
            >mdi-arrow-up</v-icon
          >
          <v-icon v-if="sortState.revised_at === 'desc'" small
            >mdi-arrow-down</v-icon
          >
          <v-icon v-if="sortState.revised_at === 'none'" small
            >mdi-arrow-up-down</v-icon
          >
        </span>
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

      <template #[`item.name`]="{ item, index }">
        <div v-if="!item.deleted_at" class="d-flex flex-row align-start">
          <div :class="newLabel(item.created_at) ? 'new-label' : 'fake-label'">
            NEW
          </div>
          <div
            class="sds-list-pdf-name flex-grow-1"
            @click.stop="emits('showSdsDetail', item, index)"
          >
            <v-icon
              :class="{ 'primary--text': isActiveSds(item.uuid) }"
              class="mr-1"
              >mdi-file-pdf-box</v-icon
            >
            <span
              :class="{ 'primary--text': isActiveSds(item.uuid) }"
              class="mr-1"
            >
              {{ omitString(item.name, 30) }}
            </span>
            <v-icon :class="{ 'primary--text': isActiveSds(item.uuid) }"
              >mdi-open-in-new</v-icon
            >
          </div>
        </div>
        <v-tooltip v-else top>
          <template #activator="{ on, attrs }">
            <v-icon
              class="mr-3"
              color="error"
              v-bind="attrs"
              v-on="on"
              @click.stop="emits('showSdsDetail', item, index)"
            >
              mdi-file-document-remove-outline
            </v-icon>
          </template>
          <span>ユーザー側で削除済みのSDS</span>
        </v-tooltip>
      </template>
      <template #[`item.uuid`]="{ item }">
        <v-chip
          v-for="(product, index) in item.sds_products.slice(0, 3)"
          :key="index"
          label
          class="date-orber-chip mx-1"
          x-small
          @click="onClickProductName(product.name)"
          style="font-family: Roboto; display: flexbox"
        >
          {{ omitString(product.name, 10) }}
        </v-chip>
        <v-chip
          v-if="item.sds_products.length >= 4"
          label
          class="date-orber-chip mx-1"
          x-small
        >
          +{{ item.sds_products.length - 3 }}件
        </v-chip>
      </template>
      <template #[`item.revised_at`]="{ item }">
        <div>
          {{ formatToDate(item.revised_at) }}
          <v-chip
            v-if="!!overageWarning(item.revised_at)"
            label
            class="date-orber-chip"
          >
            {{ overageWarning(item.revised_at) }}
          </v-chip>
        </div>
      </template>
      <template #[`item.created_at`]="{ item }">
        <div>
          {{ formatToDate(item.upload_at) }}
        </div>
      </template>
      <template #[`item.updated_at`]="{ item }">
        <div>
          {{ formatToDate(item.updated_at) }}
        </div>
      </template>
      <template #[`item.created_user`]="{ item }">
        <div v-if="item.created_user">
          <div>
            {{ item.created_user.last_name }}
            {{ item.created_user.middle_name }}
            {{ item.created_user.first_name }}
          </div>
          <div>
            <span
              >部署:
              {{
                getJoinedDepartmentName(item.created_user?.departments)
              }}</span
            >
          </div>
        </div>
      </template>
      <template #[`item.departments`]="{ item }">
        <div>
          {{ getJoinedDepartmentName(item.departments) }}
        </div>
      </template>
      <template #[`item.tags`]="{ item }">
        <div>
          <v-chip
            v-for="(tag, index) in item.tags"
            :key="index"
            :style="{
              backgroundColor: `rgba(${getTagColor(tag.color)}, 0.24)`,
              color: `rgba(${getTagColor(tag.color)}, 1)`,
              borderRadius: '4px',
            }"
            class="my-1 mx-1"
            density="compact"
            size="x-small"
            small
            rounded
          >
            {{ tag.name }}
          </v-chip>
        </div>
      </template>
      <template #[`footer.page-text`]> </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { getJoinedDepartmentName } from '@/utils/string';
import { SortState } from '@/views/composables/main/general/useSds';
import { DateTime } from 'luxon';
import { PropType, nextTick, onMounted, ref, watch } from 'vue';

import { Sds } from '@/interfaces/model/general/sds';
import { formatToDate, omitString } from '@/lib/formatter';
import { getTagColor } from '@/lib/tag';

const props = defineProps({
  safetyDataSheets: {
    type: Array as PropType<Array<Sds>>,
    default: () => [
      {
        id: 1,
        uuid: '5bcee672-8a7b-4c69-8929-7d7653adfa59',
        name: 'ethanol.pdf',
        note: 'メモ',
        admin_note: 'メモ',
        timestamp: 1560000000,
        status_id: 10000,
        company_id: '9b0186d2-26fc-4dc8-833d-14904d31610e',
        user_id: '09c94b5b-feb4-430f-b1e5-aa18c7587e17',
        published_at: '2022-10-03',
        revised_at: '2022-10-03',
        created_at: '2022-10-03T06:40:48.580289',
        updated_at: '2022-10-03T06:40:48.580289',
        deleted_at: null,
      },
    ],
  },
  total: {
    type: Number,
    default: 1,
  },
  allSdsCheck: {
    type: Boolean,
    default: false,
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
  activeSds: {
    type: Object as PropType<Sds>,
    default: undefined,
  },
  sortState: {
    type: Object as PropType<SortState>,
    default: () => ({
      name: 'none',
      revised_at: 'none',
      created_at: 'none',
      updated_at: 'none',
    }),
  },
  toggleSort: {
    type: Function as PropType<(column: string) => void>,
    required: true,
  },
  onClickProductName: {
    type: Function as PropType<(name: string) => void>,
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'showSdsDetail', item: Sds, index: number): void;
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
}>();

const updatePage = (e: number) => {
  emits('update:page', e);
};

const updateItemsPerPage = (e: number) => {
  emits('update:itemsPerPage', e);
};

const headers = [
  {
    text: '',
    value: 'check',
    sortable: false,
    width: '30px',
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: 'PDF名',
    value: 'name',
    sortable: false,
    width: '200px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: '製品名',
    value: 'uuid',
    sortable: false,
    width: '280px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: 'メモ',
    value: 'note',
    sortable: false,
    width: '100px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: '要因',
    value: 'cause',
    sortable: false,
    width: '200px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: 'SDS改訂日',
    value: 'revised_at',
    sortable: false,
    width: '140px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: 'PDFアップロード日',
    value: 'created_at',
    sortable: false,
    width: '160px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: 'チェックリスト追加日',
    value: 'updated_at',
    sortable: false,
    width: '180px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: 'アップロードユーザー',
    value: 'created_user',
    sortable: false,
    width: '155px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: '担当部署',
    value: 'departments',
    sortable: false,
    width: '120px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: 'タグ',
    value: 'tags',
    sortable: false,
    width: '60px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
];

const overageWarning = (reviseDate: string | undefined): string => {
  if (!reviseDate) {
    return '';
  }

  return DateTime.fromISO(reviseDate).diffNow('years').years <= -5
    ? '5年経過'
    : '';
};

const newLabel = (createdAt: string | undefined): boolean => {
  if (!createdAt) {
    return false;
  }

  const daysDiff = DateTime.fromISO(createdAt).diffNow('days').days;
  return daysDiff >= -14;
};

const isActiveSds = (uuid: string): boolean => {
  return uuid === props.activeSds?.uuid;
};

const dataTable = ref(null);

watch(
  () => [props.isLoading],
  ([newIsLoading]) => {
    if (!newIsLoading) {
      nextTick(() => {
        synchronizeScroll();
      });
    }
  },
  { immediate: true, flush: 'sync' }
);

onMounted(async () => {
  nextTick(() => {
    document.querySelector('.v-data-table__wrapper').style.scrollbarWidth = 'thin';
    document.querySelector('.v-data-table__wrapper').style.overflowY = 'hidden';
    document.querySelector('thead').style.position = 'sticky';
    document.querySelector('thead').style.zIndex = 5;

    document.onscroll = function () {
      const table_top = document.querySelector('.v-data-table__wrapper > table')?.getBoundingClientRect().top;
      if (table_top < 72) {
        document.querySelector('thead').style.top = 72 - table_top + 'px';
      } else {
        document.querySelector('thead').style.top = 0 + 'px';
      }
    };

    synchronizeScroll();
  });
});

const synchronizeScroll = () => {
  const tableWrapper = document.querySelector('.v-data-table__wrapper');
  const wrapper2 = document.querySelector('#wrapper2');
  const div2 = document.querySelector('#div2');

  if (tableWrapper && wrapper2 && div2) {
    const dataTableElement = dataTable.value?.$el.querySelector('table');
    if (dataTableElement) {
      const dataTableContentWidth = dataTableElement.getBoundingClientRect().width;

      div2.style.width = `${dataTableContentWidth}px`;
      tableWrapper.onscroll = function () {
        wrapper2.scrollLeft = tableWrapper.scrollLeft;
      };

      wrapper2.onscroll = function () {
        tableWrapper.scrollLeft = wrapper2.scrollLeft;
      };

      const updateWidth = () => {
        const dataTableContentWidth = dataTableElement.scrollWidth;
        div2.style.width = `${dataTableContentWidth}px`;
      };

      updateWidth();
      window.addEventListener('resize', updateWidth);
    }
  }
};

</script>
<style scoped lang="scss">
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

.v-data-table__wrapper {
  scrollbar-width: thin;
}

#wrapper2 {
  width: 100%;
  overflow-x: scroll;
  overflow-y: hidden !important;
  scrollbar-width: thin;
  top: 60px;
  position: sticky;
  z-index: 4;
}

#div2 {
  height: 1px;
  overflow-x: scroll;
  background-color: white;
}

.width-scroll {
  width: auto;
}

.v-data-table {
  ::v-deep {
    tbody {
      tr:hover:not(.v-data-table__expanded__content) {
        background: #E4E5E5 !important;
      }
    }

    table, td {
      position: relative;
      border: none; /* Remove default border */
      border-collapse: separate;
      border-spacing: 1px;
    }
    
    table {
      background-color: #D9DADB;
    }
    th, tr {
      background-color: white;
    }
    td {
      padding: 0; /* Remove padding to avoid interference */
    }

    td::before,
    td::after {
      content: '';
      position: absolute;
      z-index: 1;
    }

    /* Horizontal line (top) */
    td::before {
      top: 0;
      left: 0;
      width: 100%;
      height: 1.5px; /* Adjust thickness */
      background-color: #D9DADB; /* Horizontal line color */
    }
  }
}
</style>
