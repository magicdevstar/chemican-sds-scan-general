<template>
  <div>
    <v-data-table
      class="shades transparent"
      :headers="headers"
      :items="safetyDataSheets"
      :items-per-page="itemsPerPage"
      :page="page"
      :server-items-length="total"
      :loading="isLoading"
      @update:page="updatePage($event)"
      @update:items-per-page="updateItemsPerPage($event)"
      hide-default-footer
    >
      <template v-slot:[`header.name`]="{ header }">
        <span @click="toggleSort(header.value)" class="action-icon">
          {{ header.text }}
          <v-icon small v-if="sortState.name === 'asc'">mdi-arrow-up</v-icon>
          <v-icon small v-if="sortState.name === 'desc'">mdi-arrow-down</v-icon>
          <v-icon small v-if="sortState.name === 'none'"
            >mdi-arrow-up-down</v-icon
          >
        </span>
      </template>

      <template v-slot:[`header.revised_at`]="{ header }">
        <span @click="toggleSort(header.value)" class="action-icon">
          {{ header.text }}
          <v-icon small v-if="sortState.revised_at === 'asc'"
            >mdi-arrow-up</v-icon
          >
          <v-icon small v-if="sortState.revised_at === 'desc'"
            >mdi-arrow-down</v-icon
          >
          <v-icon small v-if="sortState.revised_at === 'none'"
            >mdi-arrow-up-down</v-icon
          >
        </span>
      </template>

      <template v-slot:[`header.updated_at`]="{ header }">
        <span @click="toggleSort(header.value)" class="action-icon">
          {{ header.text }}
          <v-icon small v-if="sortState.updated_at === 'asc'"
            >mdi-arrow-up</v-icon
          >
          <v-icon small v-if="sortState.updated_at === 'desc'"
            >mdi-arrow-down</v-icon
          >
          <v-icon small v-if="sortState.updated_at === 'none'"
            >mdi-arrow-up-down</v-icon
          >
        </span>
      </template>

      <template v-slot:[`header.created_at`]="{ header }">
        <span @click="toggleSort(header.value)" class="action-icon">
          {{ header.text }}
          <v-icon small v-if="sortState.created_at === 'asc'"
            >mdi-arrow-up</v-icon
          >
          <v-icon small v-if="sortState.created_at === 'desc'"
            >mdi-arrow-down</v-icon
          >
          <v-icon small v-if="sortState.created_at === 'none'"
            >mdi-arrow-up-down</v-icon
          >
        </span>
      </template>

      <template v-slot:item.name="{ item, index }">
        <div v-if="!item.deleted_at" class="d-flex flex-row align-start">
          <div :class="newLabel(item.created_at) ? 'new-label' : 'fake-label'">
            NEW
          </div>
          <div
            @click.stop="emits('showSdsDetail', item, index)"
            class="sds-list-pdf-name flex-grow-1"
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
        <v-tooltip top v-else>
          <template v-slot:activator="{ on, attrs }">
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
      <template v-slot:item.uuid="{ item }">
        <v-chip
          label
          class="date-orber-chip mx-1"
          @click="onClickProductName(product.name)"
          x-small
          v-for="(product, index) in item.sds_products.slice(0, 3)"
          :key="index"
        >
          {{ omitString(product.name, 10) }}
        </v-chip>
        <v-chip
          label
          class="date-orber-chip mx-1"
          x-small
          v-if="item.sds_products.length >= 4"
        >
          +{{ item.sds_products.length - 3 }}件
        </v-chip>
      </template>
      <template v-slot:item.revised_at="{ item }">
        <div>
          {{ formatToDate(item.revised_at) }}
          <v-chip
            label
            class="date-orber-chip"
            v-if="!!overageWarning(item.revised_at)"
          >
            {{ overageWarning(item.revised_at) }}
          </v-chip>
        </div>
      </template>
      <template v-slot:item.created_at="{ item }">
        <div>
          {{ formatToDate(item.upload_at) }}
        </div>
      </template>
      <template v-slot:item.updated_at="{ item }">
        <div>
          {{ formatToDate(item.updated_at) }}
        </div>
      </template>
      <template v-slot:item.created_user="{ item }">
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
      <template v-slot:item.departments="{ item }">
        <div>
          {{ getJoinedDepartmentName(item.departments) }}
        </div>
      </template>
      <template v-slot:item.tags="{ item }">
        <div>
          <v-chip
            class="my-1 mx-1"
            v-for="(tag, index) in item.tags"
            :key="index"
            density="compact"
            size="x-small"
            small
            color="primary"
            text-color="white"
          >
            {{ tag.name }}
          </v-chip>
        </div>
      </template>
      <template v-slot:footer.page-text> </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { FormItem } from '@/interfaces/lib/model';
import { getJoinedDepartmentName } from '@/utils/string';
import { SdsTable, SortState } from '@/views/composables/main/general/useSds';
import { DateTime } from 'luxon';
import { PropType, computed } from 'vue';

import { Sds } from '@/interfaces/model/general/sds';
import { formatToDate, omitString } from '@/lib/formatter';

export interface CompanySds extends Sds {
  check: boolean;
}

export interface CompanySdsDetail {
  title: string;
  items?: Array<CompanySdsDetailItem>;
}
export interface CompanySdsDetailItem {
  type: string;
  title: string;
  text: string;
}

export interface SelectSdsItems {
  items: Array<CompanySds>;
  value: boolean;
}
export interface SelectSdsItem {
  item: CompanySds;
  value: boolean;
}

const props = defineProps({
  safetyDataSheets: {
    type: Array as PropType<Array<CompanySds>>,
    default: [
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
        check: false,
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
  pdfBlob: {
    default: null,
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
    type: Object as PropType<SdsTable>,
    default: undefined,
  },
  sortState: {
    type: Object as PropType<SortState>,
    default: {
      name: 'none',
      revised_at: 'none',
      created_at: 'none',
      updated_at: 'none',
    },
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
  (e: 'showSdsDetail', item: CompanySds, index: number): void;
  (e: 'showPdf', item: CompanySds);
  (e: 'itemSelected', event: SelectSdsItem): void;
  (e: 'update:safetyDataSheets', event: Array<CompanySds>): void;
  (e: 'update:allSdsCheck', event: boolean): void;
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
  (e: 'fetchItems'): void;
}>();

const updatesafetyDataSheets = (index: number, e: boolean) => {
  const data = [...props.safetyDataSheets];
  data[index].check = e;

  emits('update:safetyDataSheets', data);
};

const updatePage = (e: number) => {
  emits('update:page', e);
};

const updateItemsPerPage = (e: number) => {
  emits('update:itemsPerPage', e);
};

const updateAllSdsCheck = (e: boolean) => {
  emits('update:allSdsCheck', e);
};

const fetchItems = () => {
  emits('fetchItems');
};

const headers = [
  { text: '', value: 'check', sortable: false, width: '30px' },
  { text: 'PDF名', value: 'name', sortable: false, width: '200px' },
  { text: '製品名', value: 'uuid', sortable: false, width: '280px' },
  { text: 'メモ', value: 'note', sortable: false, width: '100px' },
  { text: '要因', value: 'cause', sortable: false, width: '200px' },
  { text: 'SDS改訂日', value: 'revised_at', sortable: false, width: '140px' },
  {
    text: 'PDFアップロード日',
    value: 'created_at',
    sortable: false,
    width: '160px',
  },
  {
    text: 'チェックリスト追加日',
    value: 'updated_at',
    sortable: false,
    width: '180px',
  },
  {
    text: 'アップロードユーザー',
    value: 'created_user',
    sortable: false,
    width: '155px',
  },
  {
    text: '担当部署',
    value: 'departments',
    sortable: false,
    width: '120px',
  },
  { text: 'タグ', value: 'tags', sortable: false, width: '60px' },
];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
  'items-per-page-text': '行/ページ:',
};

const overageWarning = (reviseDate: string | undefined): string => {
  if (!reviseDate) {
    return '';
  }

  return new Date().getTime() - DateTime.fromISO(reviseDate) > 157680000 * 1000
    ? '5年経過'
    : '';
};

const newLabel = (createdAt: string | undefined): boolean => {
  if (!createdAt) {
    return false;
  }

  return new Date().getTime() - DateTime.fromISO(createdAt) <= 1209600000
    ? true
    : false;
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

const isActiveSds = (uuid: String): boolean => {
  return uuid === props.activeSds?.uuid;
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
</style>
