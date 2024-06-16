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
      :footer-props="footerProps"
      @update:page="updatePage($event), fetchItems()"
      @update:items-per-page="updateItemsPerPage($event), fetchItems()"
    >
      <template #[`header.check`]>
        <v-simple-checkbox
          :indeterminate="allSdsCheck"
          :value="allSdsCheck"
          @input="updateAllSdsCheck"
        />
      </template>
      <template #[`item.check`]="{ item, index }">
        <v-simple-checkbox
          :value="item.check"
          @input="updatesafetyDataSheets(index, $event)"
        />
      </template>
      <template #[`item.name`]="{ item }">
        <div class="sds-list-pdf-name" @click="emits('showPdf', item)">
          <v-icon
            :class="{ 'primary--text': isActiveSds(item.uuid) }"
            class="mr-1"
            >mdi-file-pdf-box</v-icon
          >
          <span
            :class="{ 'primary--text': isActiveSds(item.uuid) }"
            class="mr-1"
          >
            {{ omitString(item.name, 20) }}
          </span>
          <v-icon :class="{ 'primary--text': isActiveSds(item.uuid) }"
            >mdi-open-in-new</v-icon
          >
        </div>
      </template>
      <template #[`item.status_id`]="{ item }">
        <div>
          {{ StatusId.fromStatusId(item.status_id).text }}
        </div>
      </template>
      <template #[`item.created_at`]="{ item }">
        <div>
          {{ formatToDate(item.created_at) }}
        </div>
      </template>
      <template #[`item.comment`]="{ item }">
        <div
          v-if="item.assistant_log_cannot_analysis"
          v-html="formatToHtml(item.assistant_log_cannot_analysis[0].comment)"
        ></div>
        <div v-else></div>
      </template>
      <template #[`item.comment_created_at`]="{ item }">
        <div>
          {{
            item.assistant_log_cannot_analysis
              ? formatToDate(item.assistant_log_cannot_analysis[0].created_at)
              : ''
          }}
        </div>
      </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { Sds } from '@/interfaces/model/general/sds';
import { PropType } from 'vue';
import { StatusId } from '@/lib/enum';
import { formatToDate, omitString, formatToHtml } from '@/lib/formatter';
import { CompanySds } from './CompanySdsTable.vue';

const props = defineProps({
  safetyDataSheets: {
    type: Array as PropType<Array<CompanySds>>,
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
  pageLength: {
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
  activeSds: {
    type: Object as PropType<Sds>,
    default: undefined,
  },
});

const emits = defineEmits<{
  (e: 'showSdsDetail', item: CompanySds, index: number): void;
  (e: 'showPdf', item: CompanySds);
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
  { text: '', value: 'check', sortable: false },
  { text: 'PDF名', value: 'name', sortable: false },
  { text: 'ステータス', value: 'status_id', sortable: false },
  { text: 'PDFアップロード日', value: 'created_at', sortable: false },
  { text: 'コメント', value: 'comment', sortable: false },
  { text: 'コメント日', value: 'comment_created_at', sortable: false },
];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
  'items-per-page-text': '行/ページ:',
};

const isActiveSds = (uuid: string): boolean => {
  return uuid === props.activeSds?.uuid;
};
</script>
