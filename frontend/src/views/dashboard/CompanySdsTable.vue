<template>
  <div>
    <SdsTablePseudoScrollBar :is-loading="isLoading" />
    <v-data-table
      class="shades transparent custom-data-table"
      :headers="headers"
      :items="safetyDataSheets"
      :items-per-page="itemsPerPage"
      :page="page"
      :server-items-length="total"
      :loading="isLoading"
      :footer-props="footerProps"
      fixed-header
      @update:page="handleUpdatePage($event)"
      @update:items-per-page="handleUpdateItemsPerPage($event)"
    >
      <template #header.check>
        <v-simple-checkbox
          :indeterminate="isSelectedIndeterminateSdses"
          :value="isSelectedAllSdses"
          @input="toggleAllSelectedSdses"
        />
      </template>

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

      <!--リスクアセスメント実施日列追加-->
      <template #[`header.assessed_at`]="{ header }">
        <span class="action-icon" @click="toggleSort(header.value)">
          {{ header.text }}
          <v-icon v-if="sortState.assessed_at === 'asc'" small
            >mdi-arrow-up</v-icon
          >
          <v-icon v-if="sortState.assessed_at === 'desc'" small
            >mdi-arrow-down</v-icon
          >
          <v-icon v-if="sortState.assessed_at === 'none'" small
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
      <template #[`header.supplier_confirmed_at`]="{ header }">
        <span class="action-icon" @click="toggleSort(header.value)">
          {{ header.text }}
          <v-icon v-if="sortState.supplier_confirmed_at === 'asc'" small
            >mdi-arrow-up</v-icon
          >
          <v-icon v-if="sortState.supplier_confirmed_at === 'desc'" small
            >mdi-arrow-down</v-icon
          >
          <v-icon v-if="sortState.supplier_confirmed_at === 'none'" small
            >mdi-arrow-up-down</v-icon
          >
        </span>
      </template>

      <template #[`item.check`]="{ item }">
        <v-simple-checkbox
          :value="isSelectedSds(item.uuid)"
          @input="toggleSelectedSds(item)"
        />
      </template>
      <template #[`item.name`]="{ item, index }">
        <div
          v-if="!item.deleted_at"
          class="sds-list-pdf-name"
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
          @click="onClickProductName(product.name)"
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
      <template #[`item.manufacturers`]="{ item }">
        <div>
          <template v-for="product in item.sds_products">
            <p
              v-for="(manufacturer, j) in product.sds_section1_manufacturers"
              :key="`manufacturer-${j}`"
            >
              {{ manufacturer.name }}
            </p>
          </template>
        </div>
      </template>
      <template #item.status_id="{ item }">
        <div class="d-flex justify-center align-center flex-column">
          <span
            :class="[
              'action-icon',
              StatusId.getClassFromStatusId(item.status_id),
            ]"
            @click="
              onClickStatus(StatusId.fromStatusId(item.status_id).groupId)
            "
          >
            {{ $t(StatusId.fromStatusId(item.status_id).messageId) }}
          </span>
          <span
            v-if="
              StatusId.fromStatusId(item.status_id).value >= 30000 &&
              StatusId.fromStatusId(item.status_id).value <= 50000
            "
            class="red--text text--accent-2"
            >{{ $t(m.nonDeletable) }}</span
          >
        </div>
      </template>
      <template #[`item.revised_at`]="{ item }">
        <div>
          {{ formatToDate(item.revised_at) }}
        </div>
      </template>
      <template #[`item.supplier_confirmed_at`]="{ item }">
        <div>
          {{ formatToDate(item.supplier_confirmed_at) }}
        </div>
      </template>

      <template #[`item.revision_status`]="{ item }">
        <div v-if="RevisionStatus[item.revision_status]?.showChip">
          <v-chip
            small
            outlined
            :color="RevisionStatus[item.revision_status].fill"
          >
            {{ $t(RevisionStatus[item.revision_status].text) }}
          </v-chip>
        </div>
      </template>

      <template #[`item.created_at`]="{ item }">
        <div>
          {{ formatToDate(item.created_at) }}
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
            <span
              >{{ $t(sharedMessages.department) }}:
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
          <button
            class="left-align-button"
            @click="onClickAssigneeUsers(assignee.uuid)"
          >
            <v-tooltip right>
              <template #activator="{ on, attrs }">
                <span v-bind="attrs" v-on="on">
                  {{ assignee.last_name }}
                  {{ assignee.middle_name }}
                  {{ assignee.first_name }}
                </span>
              </template>
              <span
                >{{ $t(sharedMessages.department) }}:
                {{
                  getJoinedDepartmentName(assignee?.departments) ||
                  $t(sharedMessages.none)
                }}</span
              >
            </v-tooltip>
          </button>
        </div>
      </template>
      <template #[`item.departments`]="{ item }">
        <v-chip
          v-for="department in item.departments"
          :key="department.uuid"
          label
          small
          :color="isOwnDepartment(department.uuid) ? 'teal lighten-5' : ''"
          class="my-1"
          @click="onClickDepartment(department)"
        >
          {{ department.name }}
        </v-chip>
      </template>
      <template #[`item.tags`]="{ item }">
        <div>
          <span style="display: none">{{ isChange }}</span>
          <TagChip
            v-for="tag in item.tags"
            :key="tag.id"
            is-label
            :tag="tag"
            add-class="my-1 mx-1"
            @clickEvent="onClickTag(tag)"
          />
        </div>
      </template>
      <template #[`item.product_codes`]="{ item }">
        <v-chip
          v-for="e in item.product_codes"
          :key="e.uuid"
          label
          small
          class="my-1"
          @click="onClickProductCode(e.product_code)"
        >
          {{ e.product_code }}
        </v-chip>
      </template>
      <!--リスクアセスメント実施日列追加-->
      <template #[`item.assessed_at`]="{ item }">
        <div>
          {{ formatToDate(item.assessed_at) }}
        </div>
      </template>
      <template #[`item.actions`]="{ item }">
        <div v-if="statusIdList.includes(item.status_id)">
          <div v-if="disabledExportCreateSimple(item)">
            <v-tooltip top>
              <template #activator="{ on, attrs }">
                <v-icon
                  :class="`mr-3 ${
                    !hasPermission(P.CREATE_SIMPLE_DOWNLOAD)
                      ? 'disabled-icon'
                      : 'action-icon'
                  }`"
                  v-bind="attrs"
                  v-on="on"
                  @click.stop="exportCreateSimpleV3(item.uuid)"
                  >mdi-file-check-outline</v-icon
                >
                <span>v3.1.1</span>
              </template>
              <span
                >{{ $t(m.exportSimple) }} v3.1.1{{
                  !hasPermission(P.CREATE_SIMPLE_DOWNLOAD)
                    ? $t(m.noPermission)
                    : ''
                }}</span
              >
            </v-tooltip>
          </div>
          <div v-else>
            <v-tooltip top>
              <template #activator="{ on, attrs }">
                <v-icon class="mr-3 disabled-icon" v-bind="attrs" v-on="on"
                  >mdi-file-check-outline</v-icon
                >
                <span>v3.1.1</span>
              </template>
              <span
                >{{ $t(m.exportSimple) }} v3.1.1：
                {{ $t(m.noTargetComponents) }}</span
              >
            </v-tooltip>
          </div>
          <div v-if="disabledExportCreateSimple(item)">
            <v-tooltip top>
              <template #activator="{ on, attrs }">
                <v-icon
                  :class="`mr-3 ${
                    !hasPermission(P.CREATE_SIMPLE_DOWNLOAD)
                      ? 'disabled-icon'
                      : 'action-icon'
                  }`"
                  v-bind="attrs"
                  v-on="on"
                  @click.stop="exportCreateSimple(item.uuid)"
                  >mdi-file-check-outline</v-icon
                >
                <span>v2.5.1</span>
              </template>
              <span
                >{{ $t(m.exportSimple) }} v2.5.1{{
                  !hasPermission(P.CREATE_SIMPLE_DOWNLOAD)
                    ? $t(m.noPermission)
                    : ''
                }}</span
              >
            </v-tooltip>
          </div>
          <div v-else>
            <v-tooltip top>
              <template #activator="{ on, attrs }">
                <v-icon class="mr-3 disabled-icon" v-bind="attrs" v-on="on"
                  >mdi-file-check-outline</v-icon
                >
                <span>v2.5.1</span>
              </template>
              <span
                >{{ $t(m.exportSimple) }} v2.5.1：
                {{ $t(m.noTargetComponents) }}</span
              >
            </v-tooltip>
          </div>
        </div>
      </template>
      <template #[`footer.page-text`]>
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
import { getJoinedDepartmentName } from '@/utils/string';
import { usePermissionComposable } from '@/composables/usePermission';
import { SortState } from '@/composables/useSds';
import { PropType, computed, nextTick, onMounted, onUnmounted } from 'vue';

import { Sds } from '@/interfaces/model/general/sds';
import { Department } from '@/interfaces/model/general/department';
import { StatusId, RevisionStatus } from '@/lib/enum';
import { omitString } from '@/lib/formatter';
import { formatToDate } from '@/utils/datetime';
import { casNumberPattern } from '@/lib/regex';
import SdsTablePseudoScrollBar from '@/views/dashboard/SdsTablePseudoScrollBar.vue';
import { TagResponse } from '@/interfaces/model/general/tag';
import TagChip from '@/components/TagChip.vue';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import { useDepartmentComposable } from '@/composables/useDepartment';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  nonDeletable: '削除不可',
  exportSimple: 'CREATE SIMPLEを出力',
  noPermission: 'する権限がありません',
  noTargetComponents: 'ファイルを生成できる対象成分がありません',
});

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
        assessed_at: '2022-10-03',
        revised_at: '2022-10-03',
        created_at: '2022-10-03T06:40:48.580289',
        updated_at: '2022-10-03T06:40:48.580289',
        deleted_at: null,
      },
    ],
    required: true,
  },
  suppressPaginationFetch: {
    type: Boolean,
    default: false,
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
      assessed_at: 'none',
    }),
  },
  selectedSdses: {
    type: Array as PropType<Sds[]>,
    default: () => [],
  },
  isSelectedAllSdses: {
    type: Boolean,
    default: false,
  },
  isSelectedIndeterminateSdses: {
    type: Boolean,
    default: false,
  },
  isSelectedWholeSdses: {
    type: Boolean,
    default: false,
  },
  toggleSelectedSds: {
    type: Function as PropType<(sds: Sds) => void>,
    required: true,
  },
  toggleAllSelectedSdses: {
    type: Function as PropType<(check: boolean) => void>,
    required: true,
  },
  toggleWholeSelectedSdses: {
    type: Function as PropType<(check: boolean) => void>,
    required: true,
  },
  toggleSort: {
    type: Function as PropType<(column: string) => void>,
    required: true,
  },
  onClickProductName: {
    type: Function as PropType<(name: string) => void>,
    required: true,
  },
  onClickProductCode: {
    type: Function as PropType<(code: string) => void>,
    required: true,
  },
  onClickTag: {
    type: Function as PropType<(tag: TagResponse) => void>,
    required: true,
  },
  onClickStatus: {
    type: Function as PropType<(statusId: string) => void>,
    required: true,
  },
  onClickDepartment: {
    type: Function as PropType<(department: Department) => void>,
    required: true,
  },
  onClickAssigneeUsers: {
    type: Function as PropType<(userId: string) => void>,
    required: true,
  },
  isChange: {
    type: Number,
    default: 0,
  },
});

const emits = defineEmits<{
  (e: 'showSdsDetail', item: Sds, index: number): void;
  (e: 'update:allSdsCheck', event: boolean): void;
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
  (e: 'fetchItems'): void;
  (e: 'exportCreateSimple', sdsId: string): void;
  (e: 'exportCreateSimpleV3', sdsId: string): void;
}>();

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const { isOwnDepartment } = useDepartmentComposable();

const updatePage = (e: number) => {
  emits('update:page', e);
};

const updateItemsPerPage = (e: number) => {
  emits('update:itemsPerPage', e);
};

const fetchItems = () => {
  emits('fetchItems');
};

const exportCreateSimple = (sdsId: string) => {
  if (!hasPermission(P.CREATE_SIMPLE_DOWNLOAD)) {
    return;
  }
  emits('exportCreateSimple', sdsId);
};

const exportCreateSimpleV3 = (sdsId: string) => {
  if (!hasPermission(P.CREATE_SIMPLE_DOWNLOAD)) {
    return;
  }
  emits('exportCreateSimpleV3', sdsId);
};

const handleUpdatePage = (event) => {
  props.toggleWholeSelectedSdses(false);
  updatePage(event);
  if (!props.suppressPaginationFetch) {
    fetchItems();
  }
};

const handleUpdateItemsPerPage = (event) => {
  updateItemsPerPage(event);
  if (!props.suppressPaginationFetch) {
    fetchItems();
  }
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
    text: $t(sharedMessages.sdsName),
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
    width: '100px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.manufacturers),
    value: 'manufacturers',
    sortable: false,
    width: '160px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.analysis_status),
    value: 'status_id',
    sortable: false,
    width: '120px',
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
    text: $t(sharedMessages.sdsRevisedAt),
    value: 'revised_at',
    sortable: false,
    width: '140px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.supplierConfirmedAt),
    value: 'supplier_confirmed_at',
    sortable: false,
    width: '190px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.revisionStatus),
    sortable: false,
    value: 'revision_status',
    width: '120px',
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
  {
    text: $t(sharedMessages.productCode),
    value: 'product_codes',
    sortable: false,
    width: '120px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(sharedMessages.riskAssessmentDate),
    value: 'assessed_at',
    sortable: false,
    width: '220px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: $t(m.exportSimple),
    value: 'actions',
    sortable: false,
    width: '160px',
    class: 'grey lighten-3 font-weight-bold',
  },
];

const statusIdList = [StatusId.SECOND_CHECK_DONE.value];

const footerProps = {
  'items-per-page-options': [5, 50, 100, 200],
  'items-per-page-text': $t(sharedMessages.itemsPerPageText),
};

const disabledExportCreateSimple = (item: Sds): boolean => {
  let count = 0;
  for (const product of item.sds_products) {
    for (const material of product.sds_section3.material_list) {
      for (const cas of material.cas_list) {
        if (cas.cas_number.match(casNumberPattern)) {
          count++;
        }
      }
    }
  }
  return count > 0;
};

const pageSelectItems = computed((): Array<FormItem> => {
  return [...Array(Math.ceil(props.total / props.itemsPerPage)).keys()].map(
    (i) => {
      return {
        value: i + 1,
        text: `${i + 1} / ${Math.ceil(props.total / props.itemsPerPage)} (${$t(
          sharedMessages.totalItems,
          { total: props.total.toLocaleString() }
        )})`,
      };
    }
  );
});

const isSelectedSds = (targetUuid: Sds['uuid']) =>
  props.selectedSdses.some((sds) => sds.uuid === targetUuid);

const isActiveSds = (uuid: string): boolean => {
  return uuid === props.activeSds?.uuid;
};

onMounted(async () => {
  nextTick(() => {
    document.onscroll = () => {
      const TOP_THRESHOLD = 77;
      const tableElement = document.querySelector(
        '.v-data-table__wrapper > table'
      );
      const headerElement = document.querySelector<HTMLElement>(
        '.v-data-table-header'
      );
      if (!tableElement || !headerElement) {
        return;
      }

      const tableTopPx = tableElement.getBoundingClientRect().top;

      if (tableTopPx < TOP_THRESHOLD) {
        headerElement.style.top = TOP_THRESHOLD - tableTopPx + 'px';
      } else {
        headerElement.style.top = 0 + 'px';
      }
    };
  });
});

onUnmounted(() => {
  document.onscroll = null;
});
</script>

<style scoped lang="scss">
.action-icon {
  cursor: pointer;
}

.disabled-icon {
  opacity: 0.5;
  cursor: default !important;
}

.base-status-class {
  display: inline-block;
  padding: var(--none, 0px) 12px;
  justify-content: center;
  align-items: center;
  border-radius: 12px;
  color: #fff;
  font-family: Roboto;
  font-size: 12px;
  font-weight: 400;
  line-height: 20px;
  white-space: nowrap;
}

.left-align-button {
  text-align: left;
}

.status-else-class {
  background-color: yellow;
  color: white;
}

.status-analysis-impossible-class {
  background-color: red;
  color: white;
}

.status-analysis-complete-class {
  background-color: green;
  color: white;
}

.status-analyzing-class {
  background-color: #1976d2;
  color: white;
}

.status-pre-analysis-class {
  background-color: #616161;
  color: white;
}

.v-data-table {
  ::v-deep {
    tbody {
      tr:hover:not(.v-data-table__expanded__content) {
        background: #e4e5e5 !important;
      }
    }

    table {
      background-color: #e0e0e0;
    }

    th,
    tr {
      background-color: #f7f8f9;
    }

    .v-data-table-header {
      position: sticky;
      z-index: 5;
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
}
</style>
