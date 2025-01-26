<template>
  <v-form
    ref="form"
    v-model="isValid"
    class="sds-table-section0"
    @input="updateIsValid"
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
            <div>{{ lastUpdatedAt }}</div>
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
                <template #activator="{ on, attrs }">
                  <v-text-field
                    :value="assessedAt ? formatToDate(assessedAt) : ''"
                    label="リスクアセスメント実施日"
                    prepend-icon="mdi-calendar"
                    readonly
                    clearable
                    v-bind="attrs"
                    @click:clear="updateAssessedAt(null)"
                    v-on="on"
                  ></v-text-field>
                </template>
                <v-date-picker
                  :value="assessedAt"
                  locale="ja"
                  scrollable
                  @input="updateAssessedAt"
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
                <template #activator="{ on, attrs }">
                  <v-text-field
                    :value="
                      supplierConfirmedAt
                        ? formatToDate(supplierConfirmedAt)
                        : ''
                    "
                    label="サプライヤーへの確認日"
                    prepend-icon="mdi-calendar"
                    readonly
                    clearable
                    v-bind="attrs"
                    @click:clear="updateSupplierConfirmedAt(null)"
                    v-on="on"
                  ></v-text-field>
                </template>
                <v-date-picker
                  :value="supplierConfirmedAt"
                  locale="ja"
                  scrollable
                  @input="updateSupplierConfirmedAt"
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
                      v-if="departments.length === 0 && !isEditing"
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
                        :value="departments"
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
                        @change="$emit('update:departments', $event)"
                      />
                    </v-col>
                    <v-col style="padding: 0 0 0 12px !important" cols="12">
                      <template v-if="departments.length">
                        <v-chip
                          v-for="department in departments"
                          :key="department.uuid"
                          class="ma-1"
                          small
                          label
                          :close="
                            isEditing &&
                            !handleDepartmentItemDisabled(department)
                          "
                          @click:close="removeDepartmentId(department.uuid)"
                        >
                          {{ department.name }}
                        </v-chip>
                      </template>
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
                      v-if="selectedTags.length === 0 && !isEditing"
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
                        v-model="selectedTags"
                        :rules="[]"
                        :items="formattedTags"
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
                        @change="$emit('update:fileTags', $event)"
                      />
                    </v-col>
                    <v-col style="padding: 0 0 0 12px !important" cols="12">
                      <template v-if="selectedTags.length">
                        <v-chip
                          v-for="tag in selectedTags"
                          :key="tag.id"
                          class="ma-1"
                          small
                          label
                          :close="isEditing"
                          @click:close="removeTagId(tag.id)"
                        >
                          {{ getJoinedTagName(tag.id) }}
                        </v-chip>
                      </template>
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
            <v-textarea :value="note" label="備考" @input="updateNote" />
          </td>
        </tr>
        <tr v-if="canExportCreateSimpleCountV3 > 0">
          <td class="content-item-title col-4">CREATE SIMPLE v3.0.3</td>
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
          <td class="content-item-title col-4">CREATE SIMPLE v3.0.3</td>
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
            <div v-if="statusId >= StatusId.ERROR.value" style="color: red">
              {{
                StatusId.fromStatusId(statusId).text
              }}(以下の情報は編集できません)
            </div>
            <div v-else-if="statusId >= StatusId.SECOND_CHECK_DONE.value">
              {{ StatusId.fromStatusId(statusId).text }}
            </div>
            <div v-else style="color: red">
              {{
                StatusId.fromStatusId(statusId).text
              }}(分析完了まで以下の情報は編集できません)
            </div>
          </td>
          <td v-else>
            <div v-if="statusId >= StatusId.ERROR.value" style="color: red">
              {{
                StatusId.fromStatusId(statusId).text
              }}(以下の情報は編集できません)
            </div>
            <div v-else-if="statusId >= StatusId.SECOND_CHECK_DONE.value">
              <v-select
                :value="statusId"
                :items="statusList"
                label="ステータス"
                disabled
                @input="updateStatusId"
              />
            </div>
            <div v-else style="color: red">
              {{
                StatusId.fromStatusId(statusId).text
              }}(分析完了まで以下の情報は編集できません)
            </div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">添付ファイル</td>
          <td>
            <div v-for="(attachment, index) in attachments" :key="index">
              <div v-if="!isEditing" style="margin: 5px">
                <a
                  href="#"
                  target="_blank"
                  class="file-link"
                  @click.prevent="
                    downloadFile(attachment.uuid, attachment.name)
                  "
                >
                  {{ attachment.name }}
                </a>
              </div>
              <div v-else class="file-link">
                <v-chip close @click:close="removeAttachment(index)">
                  <v-icon left> mdi-file-document-outline </v-icon>
                  {{ attachment.name }}
                </v-chip>
              </div>
            </div>
          </td>
        </tr>
        <tr v-if="isEditing">
          <td colspan="2">
            <v-card
              class="my-4"
              outlined
              width="100%"
              style="border: dashed 1px #057857; cursor: pointer"
              @dragover.prevent
              @drop.prevent="handleFileUpload"
              @click.stop="triggerFileInput"
            >
              <input
                ref="fileInputRef"
                type="file"
                style="display: none"
                multiple
                accept=".pdf, .doc, .docx, .docm, .xlsx, .xlsm, .csv, .ppt, .pptx, .pptm, .jpg, .jpeg, .png, .txt"
                data-cy="file-input"
                @change="handleFileUpload"
              />
              <v-card-text>
                <div class="text-body1 text-center my-2">
                  ここにファイルをドロップまたはファイルを選択
                </div>
              </v-card-text>
            </v-card>

            <v-alert
              v-if="isAttachmentLimitErrorVisible"
              dense
              outlined
              color="red"
            >
              現在ご契約のプランでは、SDSに添付できるのは{{
                attachmentLimit
              }}件のファイルです。添付できるファイル数を増やしたい場合は、ケミカンメニューバー右上の「お問い合わせ」から追加オプションの購入をリクエストしてください。
            </v-alert>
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
import { computed, onMounted, PropType, ref, watch } from 'vue';
import { Department } from '@/interfaces/model/general/department';
import { StatusId, AttachmentLimitId } from '@/lib/enum';
import { useDepartmentComposable } from '@/composables/useDepartment';
import { useTagComposable } from '@/composables/useTag';
import { formatToDate, formatToDateTime } from '@/lib/formatter';
import { FormItem } from '@/interfaces/lib/model';
import { SdsProduct } from '@/interfaces/model/general/sds';
import { Tag, TagResponse } from '@/interfaces/model/general/tag';
import { Attachment } from '@/interfaces/model/general/attachment';
import { usePermissionComposable } from '@/composables/usePermission';
import { patternExtractFileExtension } from '@/lib/regex';
import { hasPdfExtension } from '@/lib/rule';
import { VForm } from 'vuetify/lib/components';
import { store } from '@/store/index';
import {
  dispatchGetAttachmentGcsSignedUrl,
  dispatchGetCompanySdsAttachmentPdf,
} from '@/store/main/actionsMain';
import { commitAddNotification } from '@/store/main/mutations';
import { MAX_FILE_SIZE } from '@/lib/constant';
import { MIME_TYPE } from '@/lib/enum/MimeType';
import UUID from 'uuidjs';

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
  lastCrossCheckEndedAt: {
    type: String,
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
    type: String as PropType<string | null>,
    default: null,
  },
  assessedAt: {
    type: String as PropType<string | null>,
    required: false,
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
  attachments: {
    type: Array as PropType<Array<Attachment>>,
    default: () => [],
  },
  companyDepartments: {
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
const form = ref<InstanceType<typeof VForm> | null>(null);
const modalDeleteProduct = ref<boolean>(false);
const selectedTags = ref<TagResponse[]>([...props.fileTags]);
const selectableTags = ref<Tag[]>([]);
const modalAssessedAt = ref<boolean>(false);
const isAttachmentLimitErrorVisible = ref<boolean>(false);
const files = ref<File[]>([]);
const attachments = ref<Attachment[]>([...props.attachments]);

const closeAssessedAtModal = () => {
  modalAssessedAt.value = false;
};
const modalSupplierConfirmedAt = ref<boolean>(false);

const closeSupplierConfirmedAtModal = () => {
  modalSupplierConfirmedAt.value = false;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:name', data: string): void;
  (e: 'update:publishedAt', data: string | null): void;
  (e: 'update:revisedAt', data: string | null): void;
  (e: 'update:supplierConfirmedAt', data: string | null): void;
  (e: 'update:assessedAt', data: string | null): void;
  (e: 'update:statusId', data: string): void;
  (e: 'update:note', data: string): void;
  (e: 'update:products', data: Array<SdsProduct>): void;
  (e: 'update:productIndex', data: number): void;
  (e: 'update:productFormItems', data: Array<FormItem>): void;
  (e: 'update:fileTags', data: TagResponse[]): void;
  (e: 'update:departments', data: Department[]): void;
  (e: 'update:attachments', data: Array<Attachment>): void;
  (e: 'exportCreateSimple', data: string): void;
  (e: 'exportCreateSimpleV3', data: string): void;
}>();

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const { tags, getCompanyTag, getJoinedTagName } = useTagComposable();

const closeDeleteProductModal = (): void => {
  modalDeleteProduct.value = false;
};

const calcName = computed({
  get: (): string => {
    return props.name;
  },
  set: (e: string): void => {
    const fileNameWithoutExtension = e.replace(patternExtractFileExtension, '');

    emits('update:name', `${fileNameWithoutExtension}.pdf`);
  },
});

const attachmentLimit = computed((): number => {
  return AttachmentLimitId.fromAttachmentLimitId(
    store.state.main.company.attachment_limit_id
  ).value;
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

const updateAssessedAt = (e: string | null) => {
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

const removeDepartmentId = (uuid: string) => {
  const departments = structuredClone(props.departments);
  const index = departments.findIndex((department) => department.uuid === uuid);
  if (index > -1) departments.splice(index, 1);
  emits('update:departments', departments);
};

const removeTagId = (id: number) => {
  const index = selectedTags.value.findIndex((tag) => tag.id === id);
  if (index > -1) selectedTags.value.splice(index, 1);
  emits('update:fileTags', [...selectedTags.value]);
};

const formattedTags = computed(() => {
  return selectableTags.value.map((tag) => {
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
  return (
    !isOwnDepartment(item.uuid) && !hasPermission(P.SDS_EDIT_OTHER_DEPARTMENT)
  );
};

const fileInputRef = ref(null);

const triggerFileInput = () => {
  if (fileInputRef.value) {
    fileInputRef.value.click();
  } else {
    console.error('File input is not available');
  }
};

const handleFileUpload = async (event) => {
  const tmp = Array.from(event.target.files);

  if (tmp.length <= 0) return;

  if (attachments.value.length + tmp.length > attachmentLimit.value) {
    isAttachmentLimitErrorVisible.value = true;
    return;
  } else {
    isAttachmentLimitErrorVisible.value = false;
  }

  const validMimeTypes = Object.values(MIME_TYPE);

  for (let i = 0; i < tmp.length; i++) {
    if (tmp[i].size > MAX_FILE_SIZE) {
      commitAddNotification(store, {
        content: `ファイルサイズが10MBの制限を超えています。: ${tmp[i].name}`,
        color: 'error',
      });
      return;
    }

    if (!validMimeTypes.includes(tmp[i].type as MIME_TYPE)) {
      commitAddNotification(store, {
        content: `ファイルタイプが無効です。: ${tmp[i].name}`,
        color: 'error',
      });
      return;
    }
  }

  try {
    if (tmp.length > 0) {
      files.value = [...files.value, ...tmp];
      const res = await dispatchGetAttachmentGcsSignedUrl(store, {
        companyId: store.state.main.company.uuid,
        sdsId: props.uuid,
        attachments: tmp.map((file) => ({
          uuid: UUID.generate(),
          sds_id: props.uuid,
          name: file.name,
          mime_type: file.type,
          gcs_signed_url: '',
        })),
      });

      attachments.value = [...attachments.value, ...res.data];
      emits('update:attachments', attachments.value);

      // Upload files to GCS using the signed URLs
      for (const attachment of res.data) {
        const file = tmp.find((f) => f.name === attachment.name);
        if (file && attachment.gcs_signed_url) {
          try {
            const response = await fetch(attachment.gcs_signed_url, {
              method: 'PUT',
              headers: {
                'x-goog-meta-sds_uuid': attachment.sds_id,
                'x-goog-meta-company_id': store.state.main.company.uuid,
                'x-goog-meta-attachment_uuid': attachment.uuid,
              },
              body: file,
            });
            if (!response.ok) {
              throw new Error(`Failed to upload file: ${response.statusText}`);
            }
            console.log('File uploaded successfully');
          } catch (error) {
            console.error('Error uploading file to GCS:', error);
          }
        }
      }
    }
  } catch (error) {
    console.error(error);
  }
};

const removeAttachment = (index: number) => {
  if (index >= 0 && index < attachments.value.length) {
    attachments.value.splice(index, 1);
    emits('update:attachments', attachments.value);
  }
};

const downloadFile = async (uuid: string, fileName: string) => {
  try {
    const response = await dispatchGetCompanySdsAttachmentPdf(store, {
      companyId: store.state.main.company.uuid,
      sdsUuid: props.uuid,
      attachmentUuid: uuid,
    });

    if (response.data) {
      const base64Data = response.data.data;
      const blob = await fetch(
        `data:application/octet-stream;base64,${base64Data}`
      ).then((res) => res.blob());
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = fileName;
      document.body.appendChild(a);
      a.click();
      a.remove();
      window.URL.revokeObjectURL(url);
    }
  } catch (error) {
    console.error('Error:', error);
  }
};

watch(
  () => props.fileTags,
  () => (selectedTags.value = [...props.fileTags])
);

onMounted(async () => {
  if (form.value) {
    form.value.validate();
  }
  await getCompanyTag();
  selectableTags.value = tags;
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
  .v-icon,
  .v-list-item__title {
    color: #757575 !important;
  }
  opacity: 0.3 !important;
}
</style>
