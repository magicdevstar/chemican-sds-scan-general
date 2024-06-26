<template>
  <v-form
    class="sds-table-section0"
    v-model="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-simple-table class="pl-5 pr-5 pb-5">
      <tbody>
        <tr>
          <td class="content-item-title col-4">SDS ID</td>
          <td>
            {{ uuid }}
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">SDS名</td>
          <td v-if="!isEditing">
            {{ name }}
          </td>
          <td v-else>
            <v-text-field
              v-model="calcName"
              :rules="[hasPdfExtension]"
              label="SDS名"
              class="sds-input"
              data-cy="input__sds-table-section0__replaced_name"
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">PDFアップロード日</td>
          <td>
            <div>{{ !!createdAt ? formatToDate(createdAt) : '' }}</div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">最終更新日時</td>
          <td>
            <div>{{lastUpdatedAt}}</div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">分析完了日時</td>
          <td>
            <div>
              {{
                lastCrossCheckEndedAt
                  ? formatToDateTime(lastCrossCheckEndedAt)
                  : ''
              }}
            </div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">リスクアセスメント実施日</td>
          <td>
            <div v-if="!isEditing">
              {{ assessedAt ? formatToDate(assessedAt) : '' }}
            </div>
            <div v-else>
              <v-dialog
                ref="dialog"
                v-model="modalAssessedAt"
                label="リスクアセスメント実施日"
                width="290px"
              >
                <template v-slot:activator="{ on, attrs }">
                  <v-text-field
                    :value="formatToDate(assessedAt)"
                    @click:clear="updateAssessdAt(null)"
                    label="リスクアセスメント実施日"
                    prepend-icon="mdi-calendar"
                    readonly
                    clearable
                    v-bind="attrs"
                    v-on="on"
                  ></v-text-field>
                </template>
                <v-date-picker
                  :value="assessedAt"
                  @input="updateAssessdAt"
                  locale="ja"
                  scrollable
                >
                  <v-spacer></v-spacer>
                  <v-btn text color="primary" @click="closeAssessedAtModal"
                    >OK</v-btn
                  >
                </v-date-picker>
              </v-dialog>
            </div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">サプライヤーへの確認日</td>
          <td>
            <div v-if="!isEditing">
              {{ supplierConfirmedAt ? formatToDate(supplierConfirmedAt) : '' }}
            </div>
            <div v-else>
              <v-dialog
                ref="dialog"
                v-model="modalSupplierConfirmedAt"
                label="サプライヤーへの確認日"
                width="290px"
              >
                <template v-slot:activator="{ on, attrs }">
                  <v-text-field
                    :value="
                      supplierConfirmedAt
                        ? formatToDate(supplierConfirmedAt)
                        : ''
                    "
                    @click:clear="updateSupplierConfirmedAt(null)"
                    label="サプライヤーへの確認日"
                    prepend-icon="mdi-calendar"
                    readonly
                    clearable
                    v-bind="attrs"
                    v-on="on"
                  ></v-text-field>
                </template>
                <v-date-picker
                  :value="supplierConfirmedAt"
                  @input="updateSupplierConfirmedAt"
                  locale="ja"
                  scrollable
                >
                  <v-spacer></v-spacer>
                  <v-btn
                    text
                    color="primary"
                    @click="closeSupplierConfirmedAtModal"
                    >OK</v-btn
                  >
                </v-date-picker>
              </v-dialog>
            </div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">担当部署</td>
          <td>
            <div class="mt-3 mb-3">
              <v-card>
                <v-container>
                  <v-row>
                    <v-alert
                      v-if="selectedDepartments.length === 0 && !isEditing"
                      width="100%"
                      height="100%"
                      style="margin-bottom: 0px !important"
                      >部署はありません。</v-alert
                    >
                    <v-col
                      v-if="isEditing"
                      style="padding-bottom: 0px !important"
                      cols="12"
                    >
                      <v-autocomplete
                        :rules="[]"
                        :items="companyDepartments"
                        v-model="selectedDepartments"
                        @change="$emit('update:formDepartments', $event)"
                        background-color="#eee"
                        hide-data
                        item-text="name"
                        item-value="uuid"
                        :item-disabled="handleDepartmentItemDisabled"
                        outlined
                        dense
                        label="担当部署"
                        multiple
                        placeholder="担当部署を追加"
                        prepend-inner-icon="mdi-account-multiple-outline"
                        return-object
                      />
                    </v-col>
                    <v-col style="padding: 0 0 0 12px !important" cols="12">
                      <v-chip
                        v-if="selectedDepartments.length"
                        v-for="department in selectedDepartments"
                        :key="department.uuid"
                        class="ma-1"
                        small
                        label
                        :close="isEditing && !handleDepartmentItemDisabled(department)"
                        @click:close="removeDepartmentId(department.uuid)"
                      >
                        {{ department.name }}
                      </v-chip>
                    </v-col>
                  </v-row>
                </v-container>
              </v-card>
            </div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">タグ</td>
          <td>
            <div class="mt-3 mb-3">
              <v-card>
                <v-container>
                  <v-row>
                    <v-alert
                      v-if="fileTags.length === 0 && !isEditing"
                      width="100%"
                      height="100%"
                      style="margin-bottom: 0px !important"
                      >タグはありません。</v-alert
                    >
                    <v-col
                      v-if="isEditing"
                      style="padding-bottom: 0px !important"
                      cols="12"
                    >
                      <v-autocomplete
                        :rules="[]"
                        :items="formattedTags"
                        :value="fileTags"
                        @input="updateFileTags"
                        background-color="#eee"
                        hide-data
                        deletable-chips
                        hide-selected
                        item-text="name"
                        item-value="id"
                        outlined
                        dense
                        label="タグ"
                        multiple
                        placeholder="タグを編集する"
                        prepend-inner-icon="mdi-tag-outline"
                        return-object
                        clearable
                      />
                    </v-col>
                    <v-col style="padding: 0 0 0 12px !important" cols="12">
                      <v-chip
                        v-if="fileTags.length"
                        v-for="tag in fileTags"
                        :key="tag.id"
                        class="ma-1"
                        small
                        label
                        :close="isEditing"
                        @click:close="removeTagId(tag.id)"
                      >
                        {{ getJoinedTagName(tag.id) }}
                      </v-chip>
                    </v-col>
                  </v-row>
                </v-container>
              </v-card>
            </div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">ケミカンからのコメント</td>
          <td>
            <div>{{ adminNote }}</div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">備考</td>
          <td v-if="!isEditing">
            <div>{{ note }}</div>
          </td>
          <td v-else>
            <v-textarea :value="note" @input="updateNote" label="備考" />
          </td>
        </tr>
        <tr v-if="canExportCreateSimpleCountV3 > 0">
          <td class="content-item-title col-4">CREATE SIMPLE v3.0.2</td>
          <td>
            <span
              :class="{ disabled: !hasPermission(P.CREATE_SIMPLE_DOWNLOAD) }"
            >
              <a @click.stop="exportCreateSimpleV3(uuid)"
                >{{ canExportCreateSimpleCountV3 }}件ファイルを生成できます</a
              >
            </span>
          </td>
        </tr>
        <tr v-else>
          <td class="content-item-title col-4">CREATE SIMPLE v3.0.2</td>
          <td>ファイルを生成できる対象がありません</td>
        </tr>
        <tr v-if="canExportCreateSimpleCount > 0">
          <td class="content-item-title col-4">CREATE SIMPLE v2.5.1</td>
          <td>
            <span
              :class="{ disabled: !hasPermission(P.CREATE_SIMPLE_DOWNLOAD) }"
            >
              <a @click.stop="exportCreateSimple(uuid)"
                >{{ canExportCreateSimpleCount }}件ファイルを生成できます</a
              >
            </span>
          </td>
        </tr>
        <tr v-else>
          <td class="content-item-title col-4">CREATE SIMPLE v2.5.1</td>
          <td>ファイルを生成できる対象がありません</td>
        </tr>
        <tr>
          <td class="content-item-title col-4">ステータス</td>
          <td v-if="!isEditing">
            <div v-if="statusId >= StatusId.SECOND_CHECK_DONE.value">
              {{ StatusId.fromStatusId(statusId).text }}
            </div>
            <div v-else style="color: red">
              {{
                StatusId.fromStatusId(statusId).text
              }}(分析完了まで以下の情報は編集できません)
            </div>
          </td>
          <td v-else>
            <div v-if="statusId >= StatusId.SECOND_CHECK_DONE.value">
              <v-select
                :value="statusId"
                @input="updateStatusId"
                :items="statusList"
                label="ステータス"
                :disabled="!readHasAdminAccess(store)"
              />
            </div>
            <div v-else style="color: red">
              {{
                StatusId.fromStatusId(statusId).text
              }}(分析完了まで以下の情報は編集できません)
            </div>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
    <v-dialog
      v-if="isEditing && modalDeleteProduct"
      v-model="modalDeleteProduct"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          製品を削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
          <p>削除するデータ</p>
          製品名:
          {{ products[selectedProductIndex].name }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="gray" text @click="closeDeleteProductModal">
            キャンセル
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="deleteProduct(), closeDeleteProductModal()"
          >
            削除する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-form>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { computed, onMounted, PropType, ref } from 'vue';
import { Department } from '@/interfaces/model/general/department';
import { StatusId } from '@/lib/enum';
import { useDepartmentComposable } from '@/views/composables/main/general/useDepartment';
import { useTagComposable } from '@/views/composables/main/general/useTag';
import { formatToDate, formatToDateTime } from '@/lib/formatter';
import store from '@/store';
import { readHasAdminAccess } from '@/store/main/getters';
import { FormItem } from '@/interfaces/lib/model';
import { SdsProduct } from '@/interfaces/model/general/sds';
import { Tag, TagResponse } from '@/interfaces/model/general/tag';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { patternExtractFileExtension } from '@/lib/regex';
import { hasPdfExtension } from '@/lib/rule';

const props = defineProps({
  productFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
    required: true,
  },
  statusList: {
    type: Array as PropType<Array<FormItem>>,
    default: () => [],
  },
  statusId: {
    type: Number,
    default: null,
  },
  uuid: {
    type: String,
    default: null,
  },
  name: {
    type: String,
    default: null,
  },
  createdAt: {
    type: String,
    default: null,
  },
  lastUpdatedAt: {
    type: String,
    default: null,
  },
  assessedAt: {
    type: String,
    required: false,
    default: null,
  },
  lastCrossCheckEndedAt: {
    type: DateTime,
    default: null,
  },
  publishedAt: {
    type: String,
    default: null,
  },
  revisedAt: {
    type: String,
    default: null,
  },
  supplierConfirmedAt: {
    type: String,
    default: null,
  },
  note: {
    type: String,
    default: '',
  },
  adminNote: {
    type: String,
    default: '',
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
  productIndex: {
    type: Number,
    default: 0,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    default: () => [],
  },
  fileTags: {
    type: Array as PropType<Array<TagResponse>>,
    required: true,
    default: () => [],
  },
  tags: {
    type: Array as PropType<Array<Tag>>,
    required: true,
  },
  formDepartments: {
    type: Array as PropType<Array<Department>>,
    required: true,
  },
  departments: {
    type: Array as PropType<Array<Department>>,
    required: true,
  },
  canExportCreateSimpleCountV3: {
    type: Number,
    default: 0,
    required: false,
  },
  canExportCreateSimpleCount: {
    type: Number,
    default: 0,
    required: false,
  },
});

const { isOwnDepartment } = useDepartmentComposable();
const selectedProductIndex = ref<number>(0);

const isValid = ref<boolean>(false);
const form = ref<any | null>(null);
const modalDeleteProduct = ref<boolean>(false);

const modalAssessedAt = ref<boolean>(false);

const closeAssessedAtModal = () => {
  modalAssessedAt.value = false;
};
const modalSupplierConfirmedAt = ref<boolean>(false);

const closeSupplierConfirmedAtModal = () => {
  modalSupplierConfirmedAt.value = false;
};

const closeDeleteProductModal = (): void => {
  modalDeleteProduct.value = false;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:name', data: string): void;
  (e: 'update:publishedAt', data: string | null): void;
  (e: 'update:revisedAt', data: string | null): void;
  (e: 'update:supplierConfirmedAt', data: string | null): void;
  (e: 'update:assessedAt', data: string | null): void;
  (e: 'update:statusId', data: Object): void;
  (e: 'update:note', data: Object): void;
  (e: 'update:products', data: Array<SdsProduct>): void;
  (e: 'update:productIndex', data: number): void;
  (e: 'update:productFormItems', data: Array<FormItem>): void;
  (e: 'update:fileTags', data: Array<TagResponse>): void;
  (e: 'update:formDepartments', data: Department[]): void;
  (e: 'exportCreateSimple', data: string): void;
  (e: 'exportCreateSimpleV3', data: string): void;
}>();

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const calcName = computed({
  get: (): string => {
    return props.name;
  },
  set: (e : string): void => {
    const fileNameWithoutExtension = e.replace(patternExtractFileExtension, '');

    emits('update:name', `${fileNameWithoutExtension}.pdf`);
  },
});

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateStatusId = (e: string) => {
  emits('update:statusId', e);
};

const updateSupplierConfirmedAt = (e: string | null) => {
  emits('update:supplierConfirmedAt', e);
};

const updateNote = (e: string) => {
  emits('update:note', e);
};

const updateAssessdAt = (e: string | null) => {
  emits('update:assessedAt', e);
};

const deleteProduct = (): void => {
  const updatedData = [...props.products];
  updatedData[selectedProductIndex.value].deleted_at =
    DateTime.local().toString();
  updatedData[selectedProductIndex.value].sds_section2_label.deleted_at =
    DateTime.local().toString();
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section1_manufacturers) {
    x.deleted_at = DateTime.local().toString();
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section1_importers) {
    x.deleted_at = DateTime.local().toString();
  }
  for (const x of updatedData[selectedProductIndex.value].sds_section2_list) {
    x.deleted_at = DateTime.local().toString();
    for (const y of x.sds_section2_hazard_list) {
      y.deleted_at = DateTime.local().toString();
    }
  }
  updatedData[selectedProductIndex.value].sds_section3.deleted_at =
    DateTime.local().toString();
  for (const x of updatedData[selectedProductIndex.value].sds_section3
    .material_list) {
    x.deleted_at = DateTime.local().toString();
    for (const y of x.cas_list) {
      y.deleted_at = DateTime.local().toString();
    }
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section8_acgih_list) {
    x.deleted_at = DateTime.local().toString();
    for (const y of x.material_list) {
      y.deleted_at = DateTime.local().toString();
      for (const z of y.cas_list) {
        z.deleted_at = DateTime.local().toString();
      }
    }
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section8_jsoh_list) {
    x.deleted_at = DateTime.local().toString();
    for (const y of x.material_list) {
      y.deleted_at = DateTime.local().toString();
      for (const z of y.cas_list) {
        z.deleted_at = DateTime.local().toString();
      }
    }
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section8_dnel_dmel_list) {
    x.deleted_at = DateTime.local().toString();
    for (const y of x.material_list) {
      y.deleted_at = DateTime.local().toString();
      for (const z of y.cas_list) {
        z.deleted_at = DateTime.local().toString();
      }
    }
  }
  for (const x of updatedData[selectedProductIndex.value].sds_section9_list) {
    x.deleted_at = DateTime.local().toString();
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section9_flash_point_list) {
    x.deleted_at = DateTime.local().toString();
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section9_boiling_point_list) {
    x.deleted_at = DateTime.local().toString();
  }
  for (const x of updatedData[selectedProductIndex.value].sds_section15_list) {
    x.deleted_at = DateTime.local().toString();
    for (const y of x.material_list) {
      y.deleted_at = DateTime.local().toString();
      for (const z of y.cas_list) {
        z.deleted_at = DateTime.local().toString();
      }
    }
  }
  emits('update:products', updatedData);

  const formItems = updatedData.map((x, idx) => {
    return {
      text: x.name,
      value: idx,
      disabled: !!x.deleted_at,
    };
  });

  emits('update:productFormItems', formItems);
};

const getJoinedTagName = (index: number) => {
  const tag = props.tags.find((tag) => tag.id === index);
  return tag ? tag.name : '';
};

const { getCompanyDepartments, companyDepartments } = useDepartmentComposable();
const { getCompanyTag } = useTagComposable();

const removeDepartmentId = (uuid: string) => {
  const index = selectedDepartments.value.findIndex(
    (department) => department.uuid === uuid
  );
  if (index > -1) selectedDepartments.value.splice(index, 1);
  emits('update:formDepartments', [...selectedDepartments.value]);
};

const removeTagId = (id: number) => {
  let fileTags = structuredClone(props.fileTags);
  const index = fileTags.findIndex((tag) => tag.id === id);
  if (index > -1) fileTags.splice(index, 1);

  emits("update:fileTags", fileTags)
};

const updateFileTags = (tags: Array<Tag>) => {
  const fileTags = tags.map((tag: Tag) => {
    return {
      id: tag.id,
      name: tag.name,
    }
  })

  emits("update:fileTags", fileTags)
};

const formattedTags = computed(() => {
  return props.tags.map((tag) => {
    return {
      id: tag.id,
      name: tag.name,
    };
  });
});

const exportCreateSimple = (sdsId: string) => {
  emits('exportCreateSimple', sdsId);
};

const exportCreateSimpleV3 = (sdsId: string) => {
  emits('exportCreateSimpleV3', sdsId);
};

const handleDepartmentItemDisabled = (item: Department) => {
  return !isOwnDepartment(item.uuid) && !hasPermission(P.SDS_EDIT_OTHER_DEPARTMENT);
}

const selectedDepartments = ref<Department[]>([...props.departments]);

onMounted(async () => {
  if (form.value) {
    form.value.validate();
  }
  getCompanyDepartments();
  await getCompanyTag();
});
</script>
<style scoped lang="scss">
.disabled {
  cursor: not-allowed;
  a {
    pointer-events: none;
    color: rgba(0, 0, 0, 0.26);
  }
}
.v-select-list ::v-deep(.v-list-item--disabled) {
  .v-icon, .v-list-item__title {
    color: #757575 !important;
  }
  opacity: 0.3 !important;
}
</style>
