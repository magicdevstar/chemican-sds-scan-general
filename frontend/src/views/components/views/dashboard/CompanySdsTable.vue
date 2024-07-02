<template>
  <div>
    <<<<<<< HEAD <div id="wrapper2">
      <div id="div2" class="width-scroll"></div>
  </div>
  <v-data-table class="shades transparent custom-data-table" :headers="headers" sticky :items="safetyDataSheets"
    :items-per-page="itemsPerPage" dense ref="dataTable" :page="page" :server-items-length="total" :loading="isLoading"
    @update:page="updatePage" @update:items-per-page="updateItemsPerPage" :footer-props="footerProps" fixed-header>

    <template v-slot:header.check>
      <v-simple-checkbox :indeterminate="allSdsCheck" :value="allSdsCheck" @input="updateAllSdsCheck" />
      =======
      <v-data-table class="shades transparent" :headers="headers" :items="safetyDataSheets"
        :items-per-page="itemsPerPage" :page="page" :server-items-length="total" :loading="isLoading"
        :footer-props="footerProps" @update:page="updatePage($event), fetchItems()"
        @update:items-per-page="updateItemsPerPage($event), fetchItems()">
        <template #[`header.check`]>
          <v-simple-checkbox :indeterminate="allSdsCheck" :value="allSdsCheck" @input="updateAllSdsCheck" />
          >>>>>>> master
        </template>

        <template #[`header.name`]="{ header }">
          <span class="action-icon" @click="toggleSort(header.value)">
            {{ header.text }}
            <v-icon v-if="sortState.name === 'asc'" small>mdi-arrow-up</v-icon>
            <v-icon v-if="sortState.name === 'desc'" small>mdi-arrow-down</v-icon>
            <v-icon v-if="sortState.name === 'none'" small>mdi-arrow-up-down</v-icon>
          </span>
        </template>

        <template #[`header.revised_at`]="{ header }">
          <span class="action-icon" @click="toggleSort(header.value)">
            {{ header.text }}
            <v-icon v-if="sortState.revised_at === 'asc'" small>mdi-arrow-up</v-icon>
            <v-icon v-if="sortState.revised_at === 'desc'" small>mdi-arrow-down</v-icon>
            <v-icon v-if="sortState.revised_at === 'none'" small>mdi-arrow-up-down</v-icon>
          </span>
        </template>

        <template #[`header.created_at`]="{ header }">
          <span class="action-icon" @click="toggleSort(header.value)">
            {{ header.text }}
            <v-icon v-if="sortState.created_at === 'asc'" small>mdi-arrow-up</v-icon>
            <v-icon v-if="sortState.created_at === 'desc'" small>mdi-arrow-down</v-icon>
            <v-icon v-if="sortState.created_at === 'none'" small>mdi-arrow-up-down</v-icon>
          </span>
        </template>
        <template #[`item.check`]="{ item, index }">
          <v-simple-checkbox :value="item.check" @input="updatesafetyDataSheets(index, $event)" />
        </template>
        <template #[`item.name`]="{ item, index }">
          <div v-if="!item.deleted_at" class="sds-list-pdf-name" @click.stop="emits('showSdsDetail', item, index)">
            <v-icon :class="{ 'primary--text': isActiveSds(item.uuid) }" class="mr-1">mdi-file-pdf-box</v-icon>
            <span :class="{ 'primary--text': isActiveSds(item.uuid) }" class="mr-1">
              {{ omitString(item.name, 30) }}
            </span>
            <v-icon :class="{ 'primary--text': isActiveSds(item.uuid) }">mdi-open-in-new</v-icon>
          </div>
          <v-tooltip v-else top>
            <template #activator="{ on, attrs }">
              <v-icon class="mr-3" color="error" v-bind="attrs" v-on="on"
                @click.stop="emits('showSdsDetail', item, index)">
                mdi-file-document-remove-outline
              </v-icon>
            </template>
            <span>ユーザー側で削除済みのSDS</span>
          </v-tooltip>
        </template>
        <<<<<<< HEAD <template v-slot:item.uuid="{ item }">
          <v-chip label small class="date-orber-chip mx-1" style="font-family:Roboto; display: flexbox;"
            v-for="(product, index) in item.sds_products.slice(0, 3)" :key="index">
            =======
            <template #[`item.uuid`]="{ item }">
              <v-chip v-for="(product, index) in item.sds_products.slice(0, 3)" :key="index" label
                class="date-orber-chip mx-1" x-small @click="onClickProductName(product.name)">
                >>>>>>> master
                {{ omitString(product.name, 10) }}
              </v-chip>
              <v-chip v-if="item.sds_products.length >= 4" label class="date-orber-chip mx-1" x-small>
                +{{ item.sds_products.length - 3 }}件
              </v-chip>
            </template>
            <<<<<<< HEAD <template v-slot:item.status_id="{ item }">
              <div class="d-flex justify-center align-center">
                <span :class="getClassFromStatusId(item.status_id)"> {{ StatusId.fromStatusId(item.status_id).text }}
                </span>
                =======
                <template #[`item.status_id`]="{ item }">
                  <div>
                    {{ StatusId.fromStatusId(item.status_id).text }}
                    >>>>>>> master
                  </div>
                </template>
                <template #[`item.revised_at`]="{ item }">
                  <div>
                    {{ formatToDate(item.revised_at) }}
                    <v-chip v-if="!!overageWarning(item.revised_at)" label class="date-orber-chip">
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
                      <span>部署:
                        {{
                        getJoinedDepartmentName(item.created_user?.departments)
                        }}</span>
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
                    <span style="display: none;">{{ isChange }}</span>
                    <v-chip class="my-1 mx-1" :class="getClassFromTag(index)" v-for="(tag, index) in item.tags"
                      :key="index" density="compact" size="x-small" small rounded>
                      {{ getJoinedTagName(tag.id) }}
                    </v-chip>
                  </div>
                </template>
                <template #[`item.actions`]="{ item }">
                  <div v-if="statusIdList.includes(item.status_id)">
                    <div v-if="disabledExportCreateSimple(item)">
                      <v-tooltip top>
                        <template #activator="{ on, attrs }">
                          <v-icon :class="`mr-3 ${
                    !hasPermission(P.CREATE_SIMPLE_DOWNLOAD)
                      ? 'disabled-icon'
                      : 'action-icon'
                  }`" v-bind="attrs" v-on="on"
                            @click.stop="exportCreateSimpleV3(item.uuid)">mdi-file-document-check-outline</v-icon>
                        </template>
                        <span>CREATE SIMPLE v3.0.2を出力{{
                          !hasPermission(P.CREATE_SIMPLE_DOWNLOAD)
                          ? 'する権限がありません'
                          : ''
                          }}</span>
                      </v-tooltip>
                    </div>
                    <div v-else>
                      <v-tooltip top>
                        <template #activator="{ on, attrs }">
                          <v-icon class="mr-3 disabled-icon" v-bind="attrs"
                            v-on="on">mdi-file-document-minus-outline</v-icon>
                        </template>
                        <span>CREATE SIMPLE
                          v3.0.2：ファイルを生成できる対象成分がありません</span>
                      </v-tooltip>
                    </div>
                    <div v-if="disabledExportCreateSimple(item)">
                      <v-tooltip top>
                        <template #activator="{ on, attrs }">
                          <v-icon :class="`mr-3 ${
                    !hasPermission(P.CREATE_SIMPLE_DOWNLOAD)
                      ? 'disabled-icon'
                      : 'action-icon'
                  }`" v-bind="attrs" v-on="on"
                            @click.stop="exportCreateSimple(item.uuid)">mdi-file-document-check-outline</v-icon>
                        </template>
                        <span>CREATE SIMPLE v2.5.1を出力{{
                          !hasPermission(P.CREATE_SIMPLE_DOWNLOAD)
                          ? 'する権限がありません'
                          : ''
                          }}</span>
                      </v-tooltip>
                    </div>
                    <div v-else>
                      <v-tooltip top>
                        <template v-slot:activator="{ on, attrs }">
                          <v-icon class="mr-3 disabled-icon" v-bind="attrs"
                            v-on="on">mdi-file-document-minus-outline</v-icon>
                          <span>v2.5.1</span>
                        </template>
                        <span>CREATE SIMPLE
                          v2.5.1：ファイルを生成できる対象成分がありません</span>
                      </v-tooltip>
                    </div>
                  </div>
                </template>
                <template #[`footer.page-text`]>
                  <v-select label="ページ選択" :items="pageSelectItems" :value="page" @input="updatePage" />
                </template>
      </v-data-table>
      </div>
    </template>

      <script setup lang="ts">
      import { FormItem } from '@/interfaces/lib/model';
      import { getJoinedDepartmentName } from '@/utils/string';
      import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
      import { SdsTable, SortState } from '@/views/composables/main/general/useSds';
      import { DateTime } from 'luxon';
      import { PropType, computed, ref, watch, nextTick, onMounted } from 'vue';

      import { Sds } from '@/interfaces/model/general/sds';
      import { StatusId } from '@/lib/enum';
      import { formatToDate, omitString } from '@/lib/formatter';
      import { casNumberPattern } from '@/lib/regex';
      import { useTagComposable } from '@/views/composables/main/general/useTag';
      import { Tag } from '@/interfaces/model/general/tag';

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
          required: true,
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
          type: Object as PropType<SdsTable>,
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
        toggleSort: {
          type: Function as PropType<(column: string) => void>,
          required: true,
        },

        tags: {
          type: Array as PropType<Array<Tag>>,
          required: true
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

      const isChange = ref(0);
      const selectableTags = ref<Tag[]>([]);

      const emits = defineEmits<{
        (e: 'showSdsDetail', item: CompanySds, index: number): void;
        (e: 'itemSelected', event: SelectSdsItem): void;
        (e: 'update:safetyDataSheets', event: Array<CompanySds>): void;
        (e: 'update:allSdsCheck', event: boolean): void;
        (e: 'update:page', page: number): void;
        (e: 'update:itemsPerPage', itemsPerPage: number): void;
        (e: 'fetchItems'): void;
        (e: 'exportCreateSimple', sdsId: string): void;
        (e: 'exportCreateSimpleV3', sdsId: string): void;
      }>();

      const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
      const { tags, getCompanyTag, getJoinedTagName } = useTagComposable();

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
        { text: '', value: 'check', sortable: false, width: '30px', class: 'grey lighten-2 font-weight-bold' },
        { text: 'SDS名', value: 'name', sortable: false, width: '200px', divider: true, class: 'grey lighten-2 font-weight-bold font-size-' },
        { text: '製品名', value: 'uuid', sortable: false, width: '280px', divider: true, class: 'grey lighten-2 font-weight-bold' },
        { text: 'ステータス', value: 'status_id', sortable: false, width: '95px', divider: true, class: 'grey lighten-2 font-weight-bold' },
        { text: 'SDS改訂日', value: 'revised_at', sortable: false, width: '140px', divider: true, class: 'grey lighten-2 font-weight-bold' },
        {
          text: 'PDFアップロード日',
          value: 'created_at',
          sortable: false,
          width: '160px',
          divider: true,
          class: 'grey lighten-2 font-weight-bold',
        },
        {
          text: 'アップロードユーザー',
          value: 'created_user',
          sortable: false,
          width: '155px',
          divider: true,
          class: 'grey lighten-2 font-weight-bold',
        },
        { text: '担当部署', value: 'departments', sortable: false, width: '120px', divider: true, class: 'grey lighten-2 font-weight-bold' },
        { text: 'タグ', value: 'tags', sortable: false, width: '60px', divider: true, class: 'grey lighten-2 font-weight-bold' },
        {
          text: 'CREATE SIMPLEを出力',
          value: 'actions',
          sortable: false,
          width: '160px',
          class: 'grey lighten-2 font-weight-bold',
        },
      ];

      const statusIdList = [
        StatusId.SECOND_CHECK_DONE.value,
        StatusId.PROCESSED.value,
        StatusId.COMPLETED.value,
      ];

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

      const disabledExportCreateSimple = (item: any): boolean => {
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

      const isActiveSds = (uuid: string): boolean => {
        return uuid === props.activeSds?.uuid;
      };

      const getClassFromStatusId = (statusId: number): String => {
        if (statusId <= 20000)
          return 'base-status-class status-pre-analysis-class'
        if (statusId <= 50000)
          return 'base-status-class status-analyzing-class';
        if (statusId == 60000)
          return 'base-status-class success';
        if (statusId == 90000)
          return 'base-status-class error';
        return 'base-status-class warning';
      };

      const getClassFromTag = (index: number): String => {
        if (index == 0)
          return 'tag-style-class-0';
        if (index == 1)
          return 'tag-style-class-1';
        return 'tag-style-class-2';
      };


      const isChange = ref(0);
      const dataTable = ref(null);

      watch(
        () => [props.isChange, props.isLoading], // Watch both isChange and isLoading
        ([newIsChange, newIsLoading]) => { // Destructure the new values
          isChange.value = newIsChange;
          // If loading has ended, call synchronizeScroll
          if (!newIsLoading) {
            nextTick(() => {
              synchronizeScroll();
            });
          }
        },
        { immediate: true, flush: 'sync' } // Options
      );

      onMounted(() => {
        nextTick(() => {
          document.querySelector('.v-data-table__wrapper').style.scrollbarWidth = 'thin';
          const dataTableElement = dataTable.value?.$el.querySelector('.v-data-table__wrapper > table');
          if (dataTableElement) {
            const theadElement = dataTableElement.querySelector('thead');
            if (theadElement) {
              const wrapper2 = document.querySelector('#wrapper2');
              const wrapper2Height = 32;
            }
          }
          synchronizeScroll();
        });
      });

      function synchronizeScroll() {

        const tableWrapper = document.querySelector('.v-data-table__wrapper');
        const wrapper2 = document.querySelector('#wrapper2');
        const div2 = document.querySelector('#div2');

        if (tableWrapper && wrapper2 && div2) {
          const dataTableElement = dataTable.value?.$el.querySelector('.v-data-table__wrapper > table');
          if (dataTableElement) {
            // Set the width of div2 to match the total content width of the data table
            const dataTableContentWidth = dataTableElement.scrollWidth;
            div2.style.width = `${dataTableContentWidth}px`;
            tableWrapper.onscroll = function () {
              wrapper2.scrollLeft = tableWrapper.scrollLeft;
            };

            wrapper2.onscroll = function () {
              tableWrapper.scrollLeft = wrapper2.scrollLeft;
            };
          }
        }
      };

      onMounted(async () => {
        await getCompanyTag();
        selectableTags.value = tags;
      });
</script>
      <style scoped lang="scss">

      .custom-divider {
        border-right: 2px solid #ff0000;
        /* Replace with your desired color */
      }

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
        color: #FFF;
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

      .custom-data-table {
        overflow-x: scroll;
      }

      .v-data-table__wrapper {
        scrollbar-width: thin;
      }

      .tag-style-class-0 {
        border-radius: 4px !important;
        background-color: #f7cdca !important;
        color: #f44336 !important;
      }

      .tag-style-class-1 {
        border-radius: 4px !important;
        background-color: #f4c4d5 !important;
        color: #eb477f !important;
      }

      .tag-style-class-2 {
        border-radius: 4px !important;
        background-color: #e1c6e7 !important;
        color: #a131b4 !important;
      }

      /* This is the size of the path of the scrollbar */
      #wrapper2 {
        width: 100%;
        overflow-x: scroll;
        overflow-y: hidden;
        scrollbar-width: thin;
        top: 64px;
        z-index: 4;
      }

      /* This div allow to make the scroll function and show the scrollbar */
      #div2 {
        height: 1px;
        overflow: scroll;
      }

      /* This is the size of the scrollbar */
      .width-scroll {
        width: auto;
      }

    </style>
