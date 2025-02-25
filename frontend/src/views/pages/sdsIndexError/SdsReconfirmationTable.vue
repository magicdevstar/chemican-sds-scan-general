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
      @update:page="emits('update:page', $event), emits('fetchItems')"
      @update:items-per-page="
        emits('update:itemsPerPage', $event), emits('fetchItems')
      "
    >
      <template #[`header.check`]>
        <v-simple-checkbox
          :indeterminate="isSelectedIndeterminateSdses"
          :value="isSelectedAllSdses"
          @input="emits('toggleAllSelectedSdses', $event)"
        />
      </template>
      <template #[`item.check`]="{ item }">
        <v-simple-checkbox
          :value="isSelectedSds(item.uuid)"
          @input="emits('toggleSelectedSds', item)"
        />
      </template>
      <template #[`item.name`]="{ item, index }">
        <div
          class="sds-list-pdf-name"
          @click="emits('showSdsDetail', item, index)"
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
          {{ $t(StatusId.fromStatusId(item.status_id).messageId) }}
        </div>
      </template>
      <template #[`item.created_at`]="{ item }">
        <div>
          {{ formatToDate(item.created_at) }}
        </div>
      </template>
      <template #[`item.departments`]="{ item }">
        <v-chip
          v-for="department in item.departments"
          :key="department.id"
          class="my-1 mr-1"
          label
          small
          >{{ department.name }}</v-chip
        >
      </template>
      <template #[`item.comment`]="{ item }">
        <!-- eslint-disable-next-line vue/no-v-html -->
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
import { StatusId } from '@/lib/enum';
import { omitString, formatToHtml } from '@/lib/formatter';
import { formatToDate } from '@/utils/datetime';
import { ReconfirmationSds } from '@/interfaces/api/general/sds';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  userComment: 'ユーザーへの確認事項',
  commentDate: 'コメント日',
});

const headers = [
  { text: '', value: 'check', sortable: false },
  { text: $t(sharedMessages.pdfName), value: 'name', sortable: false },
  {
    text: $t(sharedMessages.analysis_status),
    value: 'status_id',
    sortable: false,
  },
  {
    text: $t(sharedMessages.pdfUploadDate),
    value: 'created_at',
    sortable: false,
  },
  {
    text: $t(sharedMessages.departments),
    value: 'departments',
    sortable: false,
    width: '200px',
  },
  { text: $t(m.userComment), value: 'comment', sortable: false },
  { text: $t(m.commentDate), value: 'comment_created_at', sortable: false },
];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
  'items-per-page-text': $t(sharedMessages.itemsPerPageText),
};

const props = defineProps<{
  isLoading: boolean;
  safetyDataSheets: ReconfirmationSds[];
  selectedSdses: ReconfirmationSds[];
  isSelectedAllSdses: boolean;
  isSelectedIndeterminateSdses: boolean;
  total: number;
  page: number;
  itemsPerPage: number;
  activeSdsId?: string;
}>();

const emits = defineEmits<{
  (e: 'showSdsDetail', item: ReconfirmationSds, index: number): void;
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
  (e: 'toggleSelectedSds', sds: ReconfirmationSds): void;
  (e: 'toggleAllSelectedSdses', checked: boolean): void;
  (e: 'toggleWholeSelectedSds'): void;
  (e: 'fetchItems'): void;
}>();

const isSelectedSds = (targetUuid: ReconfirmationSds['uuid']) =>
  props.selectedSdses.some((sds) => sds.uuid === targetUuid);

const isActiveSds = (uuid: string): boolean => {
  return uuid === props.activeSdsId;
};
</script>
