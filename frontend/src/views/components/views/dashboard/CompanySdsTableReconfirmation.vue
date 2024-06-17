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
      <template #[`item.name`]="{ item, index }">
        <div
          class="sds-list-pdf-name"
          @click="
            item.statsu_id === StatusId.ERROR_RECONFIRMATION.value
              ? emits('showSdsDetail', item, index)
              : emits('showPdf', item)
          "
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
        <div v-if="item.comment" v-html="formatToHtml(item.comment)"></div>
        <div v-else></div>
      </template>
      <template #[`item.comment_created_at`]="{ item }">
        <div>
          {{
            item.comment_created_at ? formatToDate(item.comment_created_at) : ''
          }}
        </div>
      </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { ReconfirmationSds, Sds } from '@/interfaces/model/general/sds';
import { PropType } from 'vue';
import { StatusId } from '@/lib/enum';
import { formatToDate, omitString, formatToHtml } from '@/lib/formatter';

// 要確認SDS用のSDS一覧ビュー
const props = defineProps({
  safetyDataSheets: {
    type: Array as PropType<Array<ReconfirmationSds>>,
    required: true,
  },
  total: {
    type: Number,
    required: true,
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
  activeSdsId: {
    type: String,
    default: undefined,
  },
});

const emits = defineEmits<{
  (e: 'showSdsDetail', item: ReconfirmationSds, index: number): void;
  (e: 'showPdf', item: ReconfirmationSds);
  (e: 'update:safetyDataSheets', event: Array<ReconfirmationSds>): void;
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
  return uuid === props.activeSdsId;
};
</script>
