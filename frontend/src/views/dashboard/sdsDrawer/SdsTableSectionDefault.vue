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
          <td class="content-item-title col-4">{{ $t(m.sdsId) }}</td>
          <td>
            {{ uuid }}
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            {{ $t(sharedMessages.sdsName) }}
          </td>
          <td v-if="!isEditing">
            {{ name }}
          </td>
          <td v-else>
            <v-text-field
              v-model="calcName"
              :rules="[hasPdfExtension]"
              :label="$t(sharedMessages.sdsName)"
              class="sds-input"
              data-cy="input__sds-table-section0__replaced_name"
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            {{ $t(sharedMessages.pdfUploadDate) }}
          </td>
          <td>
            <div>{{ !!createdAt ? formatToDate(createdAt) : '' }}</div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            {{ $t(sharedMessages.uploadUser) }}
          </td>
          <td>
            <div>
              {{ uploadUser?.last_name }}
              {{ uploadUser?.middle_name }}
              {{ uploadUser?.first_name }}
            </div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">{{ $t(m.lastUpdatedAt) }}</td>
          <td>
            <div>{{ lastUpdatedAt }}</div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            {{ $t(m.analysisCompletionDate) }}
          </td>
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
          <td class="content-item-title col-4">
            {{ $t(sharedMessages.riskAssessmentDate) }}
          </td>
          <td>
            <div v-if="!isEditing">
              {{ assessedAt ? formatToDate(assessedAt) : '' }}
            </div>
            <div v-else>
              <v-dialog
                ref="dialog"
                v-model="modalAssessedAt"
                :label="$t(sharedMessages.riskAssessmentDate)"
                width="290px"
              >
                <template #activator="{ on, attrs }">
                  <v-text-field
                    :value="assessedAt ? formatToDate(assessedAt) : ''"
                    :label="$t(sharedMessages.riskAssessmentDate)"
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
                  <v-btn text color="primary" @click="closeAssessedAtModal">{{
                    $t(sharedMessages.ok)
                  }}</v-btn>
                </v-date-picker>
              </v-dialog>
            </div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            {{ $t(sharedMessages.assignee) }}
          </td>
          <td>
            <div class="mt-3 mb-3">
              <v-card>
                <v-container>
                  <v-row>
                    <v-col class="py-0" cols="12">
                      <template v-if="isEditing">
                        <SelectInTextField
                          class="mb-3"
                          is-chip-item-label-type
                          :text-field-placeholder="
                            $t(sharedMessages.searchAssigneeUsers)
                          "
                          :options="
                            companyUsers.map((u) => ({
                              value: u.uuid,
                              title: `${u.last_name} ${u.middle_name} ${u.first_name}`,
                            }))
                          "
                          :selected-values="assigneeUsers.map((u) => u.uuid)"
                          @onChange="handleChangeAssigneeUsers($event)"
                        />
                      </template>
                      <template v-else>
                        <v-alert
                          v-if="assigneeUsers.length === 0"
                          width="100%"
                          height="100%"
                          style="margin-bottom: 0px !important"
                          >{{ $t(m.noAssignees) }}</v-alert
                        >
                        <template v-else>
                          <v-chip
                            v-for="assignee in assigneeUsers"
                            :key="assignee.uuid"
                            class="ma-1"
                            small
                            label
                          >
                            {{ assignee?.last_name }}
                            {{ assignee?.middle_name }}
                            {{ assignee?.first_name }}
                          </v-chip>
                        </template>
                      </template>
                    </v-col>
                  </v-row>
                </v-container>
              </v-card>
            </div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            {{ $t(sharedMessages.department) }}
          </td>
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
                      >{{ $t(m.noDepartment) }}</v-alert
                    >
                    <v-col
                      v-if="isEditing"
                      style="padding-bottom: 0px !important"
                      cols="12"
                    >
                      <DepartmentSelectInTextField
                        is-chip-item-label-type
                        :text-field-placeholder="
                          $t(sharedMessages.searchDepartment)
                        "
                        class="mb-3 select-component"
                        :no-data-text="$t(m.noDepartmentFound)"
                        :options="
                          convertAnyListToSelectList(
                            companyDepartments,
                            'uuid',
                            'name'
                          )
                        "
                        :selected-values="
                          departments.map((department) => department.uuid)
                        "
                        @onChange="updateSelectDepartments($event)"
                      />
                    </v-col>
                    <v-col style="padding: 0 0 0 12px !important" cols="12">
                      <template v-if="departments.length && !props.isEditing">
                        <v-chip
                          v-for="department in departments"
                          :key="department.uuid"
                          class="ma-1"
                          small
                          label
                          :color="
                            isOwnDepartment(department.uuid)
                              ? 'teal lighten-5'
                              : ''
                          "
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
          <td class="content-item-title col-4">{{ $t(sharedMessages.tag) }}</td>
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
                      >{{ $t(m.noTags) }}</v-alert
                    >
                    <v-col
                      v-if="isEditing"
                      style="padding-bottom: 0px !important"
                      cols="12"
                    >
                      <SelectTags
                        class="mb-3 select-component"
                        is-return-tag-object
                        is-hide-title
                        :selected-tag-ids="props.fileTags.map((tag) => tag.id)"
                        @updateTags="$emit('update:fileTags', $event)"
                      />
                    </v-col>
                    <v-col style="padding: 0 0 0 12px !important" cols="12">
                      <template v-if="!props.isEditing">
                        <TagChip
                          v-for="tag in currentSettingsTags"
                          :key="tag.id"
                          :tag="tag"
                          add-class="ma-1"
                          is-label
                        />
                      </template>
                    </v-col>
                  </v-row>
                </v-container>
              </v-card>
            </div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            {{ $t(sharedMessages.productCode) }}
          </td>
          <td>
            <div>
              <v-text-field
                v-if="isEditing"
                v-model="productCode"
                dense
                clearable
                clear-icon="mdi-close-circle"
                :placeholder="$t(m.pleaseEnter)"
                :hint="$t(m.pleasePressEnter)"
                @click:clear="clearProductCode"
                @keyup.enter="updateProductCodes"
              ></v-text-field>

              <v-chip
                v-for="item in props.productCodes"
                :key="item.uuid"
                class="ma-2"
                label
                small
                :close="isEditing"
                @click:close="removeProductCode(item.uuid)"
              >
                {{ item.product_code }}
              </v-chip>
            </div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            {{ $t(m.commentFromChemican) }}
          </td>
          <td>
            <div>{{ adminNote }}</div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">{{ $t(m.remarks) }}</td>
          <td v-if="!isEditing">
            <div>
              <span v-for="(part, index) in noteParts" :key="index">
                <template v-if="part.isLink">
                  <a
                    :href="part.text"
                    target="_blank"
                    rel="noopener noreferrer"
                    >{{ part.text }}</a
                  >
                </template>
                <template v-else>
                  {{ part.text }}
                </template>
              </span>
            </div>
          </td>
          <td v-else>
            <v-textarea
              :value="note"
              :label="$t(m.remarks)"
              @input="updateNote"
            />
          </td>
        </tr>
        <tr v-if="canExportCreateSimpleCountV3 > 0">
          <td class="content-item-title col-4">CREATE SIMPLE v3.0.4</td>
          <td>
            <span
              :class="{ disabled: !hasPermission(P.CREATE_SIMPLE_DOWNLOAD) }"
            >
              <a @click.stop="exportCreateSimpleV3(uuid)">
                {{
                  $t(m.filesCanBeGenerated, {
                    count: canExportCreateSimpleCountV3,
                  })
                }}</a
              >
            </span>
          </td>
        </tr>
        <tr v-else>
          <td class="content-item-title col-4">CREATE SIMPLE v3.0.4</td>
          <td>{{ $t(m.noFilesCanBeGenerated) }}</td>
        </tr>
        <tr v-if="canExportCreateSimpleCount > 0">
          <td class="content-item-title col-4">CREATE SIMPLE v2.5.1</td>
          <td>
            <span
              :class="{ disabled: !hasPermission(P.CREATE_SIMPLE_DOWNLOAD) }"
            >
              <a @click.stop="exportCreateSimple(uuid)">{{
                $t(m.filesCanBeGenerated, { count: canExportCreateSimpleCount })
              }}</a>
            </span>
          </td>
        </tr>
        <tr v-else>
          <td class="content-item-title col-4">CREATE SIMPLE v2.5.1</td>
          <td>{{ $t(m.noFilesCanBeGenerated) }}</td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            {{ $t(sharedMessages.analysis_status) }}
          </td>
          <td>
            <StateChip
              :value="StatusId.fromStatusId(statusId).messageId"
              :class="
                statusChipClass(StatusId.fromStatusId(statusId).messageId)
              "
            />
            <div v-if="!canEdit" style="color: red">
              {{ $t(m.noEditBelowUntilAnalysis) }}
            </div>
          </td>
        </tr>
        <tr>
          <td
            class="col-4"
            colspan="2"
            style="position: relative; padding: 8px 16px"
          >
            <div class="content-item-title">
              {{ $t(m.attachments) }}
            </div>
            <div
              v-if="isUploading"
              style="position: absolute; top: 0; left: 0%; width: 100%"
            >
              <v-progress-linear
                indeterminate
                color="#057857"
                height="4"
              ></v-progress-linear>
            </div>
            <div style="padding: 12px">
              <div v-for="(attachment, index) in attachments" :key="index">
                <div v-if="!isEditing" style="margin: 5px">
                  <template v-if="index < attachmentLimit">
                    <span v-if="!hasPermission(P.SDS_DOWNLOAD)">
                      {{ attachment.name }}
                    </span>
                    <a
                      v-else
                      href="#"
                      target="_blank"
                      class="file-link"
                      @click.prevent="
                        downloadFile(attachment.uuid, attachment.name)
                      "
                    >
                      {{ attachment.name }}
                    </a>
                  </template>
                  <template v-else>
                    <span class="disabled-attachment">
                      {{ attachment.name }}
                    </span>
                  </template>
                </div>
                
                <!-- Attachments List -->
                <div v-for="(attachment, index) in attachments.slice(0, calcCountOfDisplayedAttachments(isAttachmentsFolded, isEditing))" :key="index">
                  <div v-if="!isEditing" style="margin: 5px">
                    <template v-if="index < attachmentLimit">
                      <v-chip v-if="!hasPermission(P.SDS_DOWNLOAD)">
                        <v-icon left>mdi-file-document-outline</v-icon>
                        {{ attachment.name }}
                      </v-chip>
                      <v-chip
                        v-else
                        href="#"
                        target="_blank"
                        class="file-link"
                        @click.prevent="downloadFile(attachment.uuid, attachment.name)"
                      >
                        <v-icon left>mdi-file-document-outline</v-icon>
                        {{ attachment.name }}
                      </v-chip>
                    </template>
                    <template v-else>
                      <span class="disabled-attachment">
                        {{ attachment.name }}
                      </span>
                    </template>
                  </div>
                  <div v-else class="file-link" style="margin: 5px">
                    <v-chip close @click:close="removeAttachment(index)">
                      <v-icon left>mdi-file-document-outline</v-icon>
                      {{ attachment.name }}
                    </v-chip>
                  </div>
                </div>
                
                <!-- Attachment Folding Controls -->
                <div v-if="canFoldItems() && !isEditing">
                  <div v-if="isAttachmentsFolded" class="d-flex accordion-btn" @click="toggleToFoldAttachments">
                    <v-icon size="20" color="primary">mdi-plus</v-icon>
                    <p class="ma-0">もっと見る</p>
                  </div>
                  <div v-else class="d-flex accordion-btn" @click="toggleToFoldAttachments">
                    <v-icon size="20" color="primary">mdi-minus</v-icon>
                    <p class="ma-0">閉じる</p>
                  </div>
                </div>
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
                  {{ $t(m.fileUploadPrompt) }}
                </div>
              </v-card-text>
            </v-card>

            <v-alert
              v-if="isAttachmentLimitErrorVisible"
              dense
              outlined
              color="red"
            >
              {{ $t(m.attachmentLimitError, { count: attachmentLimit }) }}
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
          {{ $t(sharedMessages.deleteProduct) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(sharedMessages.deleteWarning) }}<br />
          <p>{{ $t(sharedMessages.dataToDelete) }}</p>
          {{ $t(sharedMessages.productName) }}:
          {{ products[selectedProductIndex].name }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="gray" text @click="closeDeleteProductModal">
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="deleteProduct(), closeDeleteProductModal()"
          >
            {{ $t(sharedMessages.delete) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-form>
</template>

<script setup lang="ts">
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import { computed, onMounted, PropType, ref, watch } from 'vue';
import { Department } from '@/interfaces/model/general/department';
import { StatusId, AttachmentLimitId } from '@/lib/enum';
import { useDepartmentComposable } from '@/composables/useDepartment';
import { useTagComposable } from '@/composables/useTag';
import { formatToDate, formatToDateTime, now } from '@/utils/datetime';
import { FormItem } from '@/interfaces/lib/model';
import { SdsProduct } from '@/interfaces/model/general/sds';
import { Tag, TagResponse } from '@/interfaces/model/general/tag';

import { Attachment } from '@/interfaces/model/general/attachment';
import { ProductCode } from '@/interfaces/model/general/product_code';
import { User } from '@/interfaces/vuex/user';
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

import sharedMessages from '@/lib/shared-messages';
import SelectTags from '@/components/SelectTags.vue';
import TagChip from '@/components/TagChip.vue';
import StateChip from '@/components/StateChip.vue';
import SelectInTextField from '@/components/SelectInTextField.vue';
import DepartmentSelectInTextField from '@/components/DepartmentSelectInTextField.vue';
import { convertAnyListToSelectList } from '@/lib/formItem';
import { splitTextWithLinks } from '@/utils/splitTextWithLinks';

const t = i18n.tc.bind(i18n);

const m = defineMessages({
  sdsId: 'SDS ID',
  lastUpdatedAt: '最終更新日時',
  analysisCompletionDate: '分析完了日時',
  noAssignees: '担当ユーザーはいません。',
  noDepartment: '部署はありません。',
  noDepartmentFound: '部署が見つかりませんでした。',
  noTags: 'タグはありません。',
  commentFromChemican: 'ケミカンからのコメント',
  remarks: '備考',
  filesCanBeGenerated: '{count}件ファイルを生成できます',
  noFilesCanBeGenerated: 'ファイルを生成できる対象がありません',
  noEditBelowUntilAnalysis: '(分析完了まで以下の情報は編集できません)',
  pleaseEnter: '入力してください',
  pleasePressEnter: '入力後はEnterを押して確定してください',
  attachmentLimitError:
    '現在ご契約のプランでは、SDSに添付できるのは{count}件のファイルです。添付できるファイル数を増やしたい場合は、ケミカンメニューバー右上の「お問い合わせ」から追加オプションの購入をリクエストしてください。',
  uploadFileSizeLimitError: 'ファイルサイズが10MBの制限を超えています',
  uploadFileTypeError: 'ファイルタイプが無効です。',
  fileUploadPrompt: 'ここにファイルをドロップまたはファイルを選択',
  attachments: '添付ファイル',
  downloadInformationText: '各ファイルをクリックするとダウンロードいただけます',
});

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
  uploadUser: {
    type: Object as PropType<User | null>,
    default: null,
  },
  assigneeUsers: {
    type: Array as PropType<User[]>,
    default: () => [],
  },
  companyUsers: {
    type: Array as PropType<User[]>,
    default: () => [],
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
  productCodes: {
    type: Array as PropType<Array<ProductCode>>,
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
  statusOptions: {
    type: Array as PropType<{ value: string; state: string }[]>,
    required: false,
    default: () => [],
  },
});

const MIN_FOLDED_ATTACHMENTS_COUNT = 10;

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
const localAttachments = ref<Attachment[]>([]);
const isAttachmentsFolded = ref<boolean>(true);
const productCode = ref<string>('');
const localProductCodes = ref<ProductCode[]>([]);
const isUploading = ref<boolean>(false);

const clearProductCode = () => {
  productCode.value = '';
};

const updateProductCodes = () => {
  if (productCode.value.trim()) {
    const newProductCode: ProductCode = {
      uuid: UUID.generate(),
      sds_id: props.uuid,
      product_code: productCode.value.trim(),
    };
    const updatedProductCodes = [...localProductCodes.value, newProductCode];
    productCode.value = '';
    localProductCodes.value = updatedProductCodes;
    emits('update:productCodes', updatedProductCodes);
  }
};

const removeProductCode = (uuid: string) => {
  const updatedProductCodes = localProductCodes.value.filter(
    (item) => item.uuid !== uuid
  );
  localProductCodes.value = updatedProductCodes;
  emits('update:productCodes', updatedProductCodes);
};

const closeAssessedAtModal = () => {
  modalAssessedAt.value = false;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:name', data: string): void;
  (e: 'update:publishedAt', data: string | null): void;
  (e: 'update:revisedAt', data: string | null): void;
  (e: 'update:assessedAt', data: string | null): void;
  (e: 'update:statusId', data: string): void;
  (e: 'update:note', data: string): void;
  (e: 'update:products', data: Array<SdsProduct>): void;
  (e: 'update:productIndex', data: number): void;
  (e: 'update:productFormItems', data: Array<FormItem>): void;
  (e: 'update:productCodes', data: ProductCode[]): void;
  (e: 'update:fileTags', data: TagResponse[]): void;
  (e: 'update:assigneeUsers', data: User[]): void;
  (e: 'update:departments', data: Department[]): void;
  (e: 'update:attachments', data: Array<Attachment>): void;
  (e: 'exportCreateSimple', data: string): void;
  (e: 'exportCreateSimpleV3', data: string): void;
  (e: 'update:isUploading', data: boolean): void;
}>();

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const { tags, getCompanyTag } = useTagComposable();

const closeDeleteProductModal = (): void => {
  modalDeleteProduct.value = false;
};

const toggleToFoldAttachments = (): void => {
  isAttachmentsFolded.value = !isAttachmentsFolded.value;
};

const canFoldItems = (): boolean => {
  return props.attachments.length > MIN_FOLDED_ATTACHMENTS_COUNT;
};

const calcCountOfDisplayedAttachments = (
  isFolded: boolean,
  featureDisabled: boolean
): number => {
  return isFolded && !featureDisabled
    ? Math.min(props.attachments.length, MIN_FOLDED_ATTACHMENTS_COUNT)
    : props.attachments.length;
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

/* get the limit of upload pdf files */
const attachmentLimit = computed((): number => {
  return AttachmentLimitId.fromAttachmentLimitId(
    store.state.main.company.attachment_limit_id
  ).value;
});

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateNote = (e: string) => {
  emits('update:note', e);
};

const updateAssessedAt = (e: string | null) => {
  emits('update:assessedAt', e);
};

const deleteProduct = (): void => {
  const updatedData = [...props.products];
  updatedData[selectedProductIndex.value].deleted_at = now().toString();
  updatedData[selectedProductIndex.value].sds_section2_label.deleted_at =
    now().toString();
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section1_manufacturers) {
    x.deleted_at = now().toString();
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section1_importers) {
    x.deleted_at = now().toString();
  }
  for (const x of updatedData[selectedProductIndex.value].sds_section2_list) {
    x.deleted_at = now().toString();
    for (const y of x.sds_section2_hazard_list) {
      y.deleted_at = now().toString();
    }
  }
  updatedData[selectedProductIndex.value].sds_section3.deleted_at =
    now().toString();
  for (const x of updatedData[selectedProductIndex.value].sds_section3
    .material_list) {
    x.deleted_at = now().toString();
    for (const y of x.cas_list) {
      y.deleted_at = now().toString();
    }
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section8_acgih_list) {
    x.deleted_at = now().toString();
    for (const y of x.material_list) {
      y.deleted_at = now().toString();
      for (const z of y.cas_list) {
        z.deleted_at = now().toString();
      }
    }
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section8_jsoh_list) {
    x.deleted_at = now().toString();
    for (const y of x.material_list) {
      y.deleted_at = now().toString();
      for (const z of y.cas_list) {
        z.deleted_at = now().toString();
      }
    }
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section8_dnel_dmel_list) {
    x.deleted_at = now().toString();
    for (const y of x.material_list) {
      y.deleted_at = now().toString();
      for (const z of y.cas_list) {
        z.deleted_at = now().toString();
      }
    }
  }
  for (const x of updatedData[selectedProductIndex.value].sds_section9_list) {
    x.deleted_at = now().toString();
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section9_flash_point_list) {
    x.deleted_at = now().toString();
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section9_boiling_point_list) {
    x.deleted_at = now().toString();
  }
  for (const x of updatedData[selectedProductIndex.value].sds_section15_list) {
    x.deleted_at = now().toString();
    for (const y of x.material_list) {
      y.deleted_at = now().toString();
      for (const z of y.cas_list) {
        z.deleted_at = now().toString();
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

const noteParts = computed(() => {
  return splitTextWithLinks(props.note);
});

const updateSelectDepartments = (updateValues: string[]) => {
  const formattedSelectDepartment = updateValues
    .map((d) => props.companyDepartments.find((cd) => cd.uuid === d))
    .filter((d) => !!d);
  emits('update:departments', formattedSelectDepartment);
};

const currentSettingsTags = computed(() =>
  tags.value.filter((tag) =>
    props.fileTags.map((fileTag) => fileTag.id).includes(tag.id)
  )
);

const statusChipClass = (stateValue: string): string => {
  const state = props.statusOptions.find((state) => state.value === stateValue);
  return state ? state.state : '';
};

const exportCreateSimple = (sdsId: string) => {
  emits('exportCreateSimple', sdsId);
};

const exportCreateSimpleV3 = (sdsId: string) => {
  emits('exportCreateSimpleV3', sdsId);
};

const fileInputRef = ref(null);

const triggerFileInput = () => {
  if (fileInputRef.value) {
    fileInputRef.value.click();
  } else {
    console.error('File input is not available');
  }
};

const handleFileUpload = async (e: Event) => {
  let tmp: Array<File> = [];

  if (
    !(
      e instanceof DragEvent &&
      e.dataTransfer &&
      e.dataTransfer.files.length
    ) &&
    !(
      e.target &&
      (e.target as HTMLInputElement).files &&
      (e.target as HTMLInputElement).files.length
    )
  ) {
    return;
  }

  if (e instanceof DragEvent && e.dataTransfer && e.dataTransfer.files.length) {
    tmp = Array.from(e.dataTransfer.files);
  }

  if (
    e.target &&
    (e.target as HTMLInputElement).files &&
    (e.target as HTMLInputElement).files.length
  ) {
    tmp = Array.from((e.target as HTMLInputElement).files);
  }

  if (localAttachments.value.length + tmp.length > attachmentLimit.value) {
    isAttachmentLimitErrorVisible.value = true;
    return;
  } else {
    isAttachmentLimitErrorVisible.value = false;
  }

  const validMimeTypes = Object.values(MIME_TYPE);

  for (let i = 0; i < tmp.length; i++) {
    if (tmp[i].size > MAX_FILE_SIZE) {
      commitAddNotification(store, {
        content: `${t(m.uploadFileSizeLimitError)}: ${tmp[i].name}`,
        color: 'error',
      });
      return;
    }

    if (!validMimeTypes.includes(tmp[i].type.toLowerCase() as MIME_TYPE)) {
      commitAddNotification(store, {
        content: `${t(m.uploadFileTypeError)}: ${tmp[i].name}`,
        color: 'error',
      });
      return;
    }
  }

  try {
    if (tmp.length > 0) {
      isUploading.value = true;
      emits('update:isUploading', true);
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

      const updatedAttachments = [...localAttachments.value, ...res.data];
      emits('update:attachments', updatedAttachments);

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
      isUploading.value = false;
      emits('update:isUploading', false);
    }
  } catch (error) {
    console.error(error);
    isUploading.value = false;
    emits('update:isUploading', false);
  }
};

const removeAttachment = (index: number) => {
  if (index >= 0 && index < localAttachments.value.length) {
    localAttachments.value.splice(index, 1);
    emits('update:attachments', localAttachments.value);
  }
};

const downloadFile = async (uuid: string, fileName: string) => {
  if (!hasPermission(P.SDS_DOWNLOAD)) return;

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

const handleChangeAssigneeUsers = (uuids: string[]) => {
  const users = uuids
    .map((id) => props.companyUsers.find((user) => user.uuid === id))
    .filter((u) => !!u);
  emits('update:assigneeUsers', users);
};

watch(
  () => props.fileTags,
  () => (selectedTags.value = [...props.fileTags])
);

watch(
  () => props.productCodes,
  (newProductCodes) => {
    localProductCodes.value = [...newProductCodes];
  },
  { immediate: true }
);

watch(
  () => props.attachments,
  (newAttachments) => {
    localAttachments.value = [...newAttachments];
  },
  { immediate: true }
);

onMounted(async () => {
  if (form.value) {
    form.value.validate();
  }
  await getCompanyTag();
  selectableTags.value = tags;
});
const updatableValuesNum = StatusId.updatableValues();
const canEdit = computed((): boolean => {
  return updatableValuesNum.includes(props.statusId);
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

.select-component {
  margin-top: -16px;
}

<<<<<<< HEAD
.download-indicator {
  color: rgba(0, 0, 0, 0.7);
  font-size: 12px;
}

.accordion-btn {
  cursor: pointer;
=======
.disabled-attachment {
  color: #aaa;
>>>>>>> 639a7a4d9 (disable the pdf-import out of attachment limit)
}
</style>
