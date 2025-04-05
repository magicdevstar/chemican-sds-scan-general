<template>
  <div>
    <!-- insert into scrollbar here -->
    <SdsTablePseudoScrollBar />
    <v-data-table
      ref="dataTable"
      class="shades transparent custom-data-table"
      :headers="headers"
      :items="safetyDataSheets"
      :items-per-page="itemsPerPage"
      :page="page"
      :server-items-length="total"
      :loading="isLoading"
      hide-default-footer
      fixed-header
      @update:page="updatePage($event)"
      @update:items-per-page="updateItemsPerPage($event)"
    >
      <template #[`header.name`]="{ header }">
        <span class="action-icon" @click="emits('toggleSort', header.value)">
          {{ $t(sharedMessages.pdfName) }}
          <v-icon v-if="sortState.name === 'asc'" small>mdi-arrow-up</v-icon>
          <v-icon v-if="sortState.name === 'desc'" small>mdi-arrow-down</v-icon>
          <v-icon v-if="sortState.name === 'none'" small
            >mdi-arrow-up-down</v-icon
          >
        </span>
      </template>
      <template #[`header.revised_at`]="{ header }">
        <span class="action-icon" @click="emits('toggleSort', header.value)">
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
        <span class="action-icon" @click="emits('toggleSort', header.value)">
          {{ $t(sharedMessages.checklistAddDate) }}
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
        <span class="action-icon" @click="emits('toggleSort', header.value)">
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
          <span>{{ $t(sharedMessages.deletedSdsWarning) }}</span>
        </v-tooltip>
      </template>

      <template #[`item.uuid`]="{ item }">
        <v-chip
          v-for="(product, index) in item.sds_products.slice(0, 3)"
          :key="index"
          label
          class="date-orber-chip mx-1"
          x-small
          style="font-family: Roboto; display: flexbox"
          @click="emits('onClickProductName', product.name)"
        >
          {{ omitString(product.name, 10) }}
        </v-chip>
        <v-chip
          v-if="item.sds_products.length >= 4"
          label
          class="date-orber-chip mx-1"
          x-small
        >
          +{{ item.sds_products.length - 3 }}{{ $t(sharedMessages.more) }}
        </v-chip>
      </template>
      <template #[`item.revised_at`]="{ item }">
        <div>
          {{ formatToDate(item.revised_at) }}
        </div>
      </template>
      <template #[`item.created_at`]="{ item }">
        <div>
          {{ formatToDate(item.upload_at) }}
        </div>
        <v-chip v-if="item.is_new_sds" color="primary" class="chip" small>{{
          $t(sharedMessages.newSds)
        }}</v-chip>
      </template>
      <template #[`item.updated_at`]="{ item }">
        <div>
          {{ formatToDate(item.updated_at) }}
          <v-chip
            v-if="item.is_new_checklist"
            color="#cf3916"
            text-color="white"
            class="chip"
            small
            >{{ $t(sharedMessages.newAddition) }}</v-chip
          >
        </div>
      </template>
      <template #[`item.created_user`]="{ item }">
        <div v-if="item.created_user">
          <v-tooltip right>
            <template #activator="{ on, attrs }">
              <span v-bind="attrs" v-on="on">
                {{ item.created_user.last_name }}
                {{ item.created_user.middle_name }}
                {{ item.created_user.first_name }}
              </span>
            </template>
            <span>
              {{ $t(sharedMessages.departments) }}:
              {{
                getJoinedDepartmentName(item.created_user?.departments) ||
                $t(sharedMessages.none)
              }}</span
            >
          </v-tooltip>
        </div>
      </template>
      <template #[`item.assignee_users`]="{ item }">
        <div v-for="assignee in item.assignee_users" :key="assignee.uuid">
          <v-tooltip right>
            <template #activator="{ on, attrs }">
              <span v-bind="attrs" v-on="on">
                {{ assignee.last_name }}
                {{ assignee.middle_name }}
                {{ assignee.first_name }}
              </span>
            </template>
            <span>
              {{ $t(sharedMessages.departments) }}:
              {{
                getJoinedDepartmentName(assignee?.departments) ||
                $t(sharedMessages.none)
              }}</span
            >
          </v-tooltip>
        </div>
      </template>
      <template #[`item.departments`]="{ item }">
        <v-chip
          v-for="(department, index) in item.departments"
          :key="index"
          label
          small
          :color="isOwnDepartment(department.uuid) ? 'teal lighten-5' : ''"
          class="my-1"
          @click="emits('onClickDepartment', department)"
        >
          {{ department.name }}
        </v-chip>
      </template>
      <template #[`item.note`]="{ item }">
        <div class="note">
          <span
            v-for="(part, index) in splitTextWithLinks(item.note)"
            :key="index"
          >
            <template v-if="part.isLink">
              <a :href="part.text" target="_blank" rel="noopener noreferrer">{{
                part.text
              }}</a>
            </template>
            <template v-else>
              {{ part.text }}
            </template>
          </span>
        </div>
      </template>
      <template #[`item.tags`]="{ item }">
        <div>
          <TagChip
            v-for="tag in item.tags"
            :key="tag.id"
            :tag="tag"
            add-class="my-1 mx-1"
            @clickEvent="emits('onClickTag', tag)"
          />
        </div>
      </template>
      <template #[`footer.page-text`]> </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { getJoinedDepartmentName } from '@/utils/string';
import { SortState } from '@/composables/useSds';
import { PropType, ref } from 'vue';
import { Sds } from '@/interfaces/model/general/sds';
import { omitString } from '@/lib/formatter';
import { formatToDate } from '@/utils/datetime';
import { TagResponse } from '@/interfaces/model/general/tag';
import { Department } from '@/interfaces/model/general/department';
import TagChip from '@/components/TagChip.vue';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import { useDepartmentComposable } from '@/composables/useDepartment';
import { splitTextWithLinks } from '@/utils/splitTextWithLinks';
// import the scrollbar component
import SdsTablePseudoScrollBar from '@/views/dashboard/SdsTablePseudoScrollBar.vue';

const $t = i18n.t.bind(i18n);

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
});

const emits = defineEmits<{
  (e: 'showSdsDetail', item: Sds, index: number): void;
  (e: 'onClickProductName', name: string): void;
  (e: 'onClickDepartment', department: Department): void;
  (e: 'onClickTag', tag: TagResponse): void;
  (e: 'toggleSort', columnName: string): void;
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
}>();

const { isOwnDepartment } = useDepartmentComposable();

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
    text: $t(sharedMessages.pdfName),
    value: 'name',
    sortable: false,
    width: '200px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.productName),
    value: 'uuid',
    sortable: false,
    width: '280px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.note),
    value: 'note',
    sortable: false,
    width: '200px',
    maxWidth: '200px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.cause),
    value: 'cause',
    sortable: false,
    width: '200px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.sdsRevisedAt),
    value: 'revised_at',
    sortable: false,
    width: '140px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.pdfUploadDate),
    value: 'created_at',
    sortable: false,
    width: '160px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.checklistAddDate),
    value: 'updated_at',
    sortable: false,
    width: '180px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.assignee),
    value: 'assignee_users',
    sortable: false,
    width: '155px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.department),
    value: 'departments',
    sortable: false,
    width: '120px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.tag),
    value: 'tags',
    sortable: false,
    width: '60px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
];

const isActiveSds = (uuid: string): boolean => {
  return uuid === props.activeSds?.uuid;
};

const dataTable = ref(null);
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

.v-data-table {
  ::v-deep {
    tbody {
      tr:hover:not(.v-data-table__expanded__content) {
        background: #e4e5e5 !important;
      }
    }

    table {
      border-spacing: 1px 1px;
      background-color: #e0e0e0;
    }

    th,
    tr {
      background-color: #f7f8f9;
    }

    .v-data-table__divider {
      border-right: none;
    }

    .v-data-table__wrapper {
      ::v-deep {
        th {
          border-bottom: thick solid #d9dadb;
        }
      }
    }
  }

  .note {
    max-width: 200px;
    word-wrap: break-word;
  }
}
</style>
