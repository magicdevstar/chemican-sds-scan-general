<template>
  <div>
    <div id="wrapper2">
      <div id="div2" class="width-scroll"></div>
    </div>
    <v-data-table
      ref="dataTable"
      class="shades transparent custom-data-table"
      :headers="headers"
      :items="safetyDataSheets"
      :items-per-page="itemsPerPage"
      :page="page"
      :server-items-length="total"
      :loading="isLoading"
      :footer-props="footerProps"
      fixed-header
      @update:page="updatePage($event), fetchItems()"
      @update:items-per-page="updateItemsPerPage($event), fetchItems()"
    >
      <template #header.check>
        <v-simple-checkbox
          :indeterminate=selectedIndeterminateSdsInPage
          :value="selectedAllSdsInPage"
          @input="toggleAllSelected"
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
      <template #item.status_id="{ item }">
        <div class="d-flex justify-center align-center">
          <span :class="StatusId.getClassFromStatusId(item.status_id)">
            {{ StatusId.fromStatusId(item.status_id).text }}
          </span>
        </div>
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
          {{ formatToDate(item.created_at) }}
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
          <span style="display: none">{{ isChange }}</span>
          <v-chip
            v-for="(tag, index) in item.tags"
            :key="index"
            class="my-1 mx-1"
            :style="{
              backgroundColor: `rgba(${getTagColor(tag.color)}, 0.24)`,
              color: `rgba(${getTagColor(tag.color)}, 1)`,
              borderRadius: '4px',
            }"
            density="compact"
            size="x-small"
            small
            rounded
          >
            {{ tag.name }}
          </v-chip>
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
                <span>v3.0.3</span>
              </template>
              <span
                >CREATE SIMPLE v3.0.3を出力{{
                  !hasPermission(P.CREATE_SIMPLE_DOWNLOAD)
                    ? 'する権限がありません'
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
                <v-span>v3.0.3</v-span>
              </template>
              <span
                >CREATE SIMPLE
                v3.0.3：ファイルを生成できる対象成分がありません</span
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
                >CREATE SIMPLE v2.5.1を出力{{
                  !hasPermission(P.CREATE_SIMPLE_DOWNLOAD)
                    ? 'する権限がありません'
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
                >CREATE SIMPLE
                v2.5.1：ファイルを生成できる対象成分がありません</span
              >
            </v-tooltip>
          </div>
        </div>
      </template>
      <template #[`footer.page-text`]>
        <v-select
          label="ページ選択"
          :items="pageSelectItems"
          :value="page"
          @input="updatePage"
        />
      </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { FormItem } from '@/interfaces/lib/model';
import { getJoinedDepartmentName } from '@/utils/string';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { SortState } from '@/views/composables/main/general/useSds';
import { DateTime } from 'luxon';
import { PropType, computed, ref, watch, nextTick, onMounted } from 'vue';

import { Sds } from '@/interfaces/model/general/sds';
import { StatusId } from '@/lib/enum';
import { formatToDate, omitString } from '@/lib/formatter';
import { getTagColor } from '@/lib/tag';
import { casNumberPattern } from '@/lib/regex';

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
    required: true,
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
    }),
  },
  selectedSdses: {
    type: Array as PropType<Sds[]>,
    default: () => ([]),
  },
  toggleSelectedSds: {
    type: Function as PropType<(sds: Sds) => void>,
    required: true,
  },
  toggleAllSelectedSds: {
    type: Function as PropType<(check: boolean, sdses: Sds[]) => void>,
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

const headers = [
  {
    text: '',
    value: 'check',
    sortable: false,
    width: '30px',
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: 'SDS名',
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
    width: '100px',
    divider: true,
    class: 'grey lighten-3 font-weight-bold',
  },
  {
    text: 'ステータス',
    value: 'status_id',
    sortable: false,
    width: '95px',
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
  {
    text: 'CREATE SIMPLEを出力',
    value: 'actions',
    sortable: false,
    width: '160px',
    class: 'grey lighten-3 font-weight-bold',
  },
];

const statusIdList = [StatusId.SECOND_CHECK_DONE.value];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
  'items-per-page-text': '行/ページ:',
};

const overageWarning = (reviseDate: string | undefined): string => {
  if (!reviseDate) {
    return '';
  }

  return DateTime.fromISO(reviseDate).diffNow('years').years <= -5
    ? '5年経過'
    : '';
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
        text: `${i + 1} / ${Math.ceil(
          props.total / props.itemsPerPage
        )} (全${props.total.toLocaleString()}件中)`,
      };
    }
  );
});

const selectedAllSdsInPage = computed((): boolean => (
  props.safetyDataSheets.length > 0 && props.safetyDataSheets.every(targetSds => props.selectedSdses.some(sds => sds.uuid === targetSds.uuid))
));

const selectedIndeterminateSdsInPage = computed((): boolean => (
  props.safetyDataSheets.length > 0 && !selectedAllSdsInPage.value && props.safetyDataSheets.some(targetSds => props.selectedSdses.some(sds => sds.uuid === targetSds.uuid))
));

const toggleAllSelected = (check :boolean) => {
  props.toggleAllSelectedSds(check, props.safetyDataSheets);
}

const isSelectedSds = (targetUuid: Sds['uuid']) => (
  props.selectedSdses.some(sds => sds.uuid === targetUuid)
);

const isActiveSds = (uuid: string): boolean => {
  return uuid === props.activeSds?.uuid;
};

const dataTable = ref(null);

watch(
  () => [props.isChange, props.isLoading],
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
    document.querySelector('.v-data-table__wrapper').style.scrollbarWidth =
      'thin';
    document.querySelector('.v-data-table__wrapper').style.overflowY = 'hidden';
    document.querySelector('thead').style.position = 'sticky';
    document.querySelector('thead').style.zIndex = 5;

    document.onscroll = function () {
      const table_top = document
        .querySelector('.v-data-table__wrapper > table')
        ?.getBoundingClientRect().top;
      if (table_top < 77) {
        document.querySelector('thead').style.top = 77 - table_top + 'px';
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
      const dataTableContentWidth =
        dataTableElement.getBoundingClientRect().width;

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

.v-data-table__wrapper {
  scrollbar-width: thin;
}

#wrapper2 {
  width: 100%;
  overflow-x: scroll;
  overflow-y: hidden !important;
  scrollbar-width: thin;
  top: 64px;
  position: sticky;
  z-index: 4;
}

#div2 {
  height: 2px;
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
}
</style>
