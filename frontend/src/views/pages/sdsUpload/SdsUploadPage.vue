<template>
  <v-main class="d-flex flex-row fill-height">
    <v-alert
      v-for="message in alertMessages"
      :key="message"
      type="error"
      dismissible
      data-cy="sds-upload-alert"
    >
      {{ message }}
    </v-alert>
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div v-if="pdfBlob" class="d-flex flex-row align-center">
        <v-spacer></v-spacer>
        <div
          class="d-flex flex-row align-center text-center pdf-display-selector"
        >
          <v-subheader class="text-no-wrap">PDFの表示</v-subheader>
          <v-select
            v-model="selectedPdfDisplayOption"
            class="custom-form-item overflow-visible"
            :items="pdfDisplayOptions"
            item-text="name"
            item-value="value"
            hide-details
            dense
            outlined
          >
          </v-select>
        </div>
      </div>

      <div class="d-flex flex-row fill-height">
        <div class="col sds-list-table">
          <v-card
            v-if="!files.length"
            class="mt-2"
            color="secondary"
            outlined
            width="100%"
          >
            <v-card-text>
              <div class="text-body1 text-left my-2">
                <v-icon large color="black">mdi-information</v-icon>
                SDS登録時の注意事項
              </div>
              <ul>
                <li>
                  ファイル形式はPDF(.pdf)です。Excel, Word, PNG, ZIP,
                  docx等のファイル形式は正常に登録できません。
                </li>
                <li>
                  アップロードできるファイル容量は、1ファイルあたり最大10MBです。超過するとアップロードできません。
                </li>
                <li>
                  パスワードで保護されたPDFファイルは解析することができません。
                  パスワード保護を解除した上でアップロードしてください。
                </li>
                <li>PDFは複数件まとめて(上限50件まで)アップロードできます。</li>
              </ul>
              <div class="text-h5 text-left my-5">
                詳細は<a :href="helpPageUrl" target="_blank">使い方ガイド</a
                >をご確認ください。
              </div>
            </v-card-text>
          </v-card>

          <div
            v-if="!files.length"
            class="text-body1 text-left font-weight-bold mt-4"
          >
            PDFをアップロード
          </div>
          <div v-if="!files.length" class="text-body1 text-left my-2">
            <v-icon color="black">mdi-alert</v-icon>
            PDFは複数件まとめてアップロードできます。
          </div>
          <v-card
            v-if="!files.length"
            class="my-4"
            outlined
            width="100%"
            style="border: dashed #057857; cursor: pointer"
            @dragover.prevent
            @drop.prevent="selectFile"
            @click.stop="clickForm"
          >
            <input
              ref="input"
              type="file"
              style="display: none"
              multiple
              accept="application/pdf"
              data-cy="file-input"
              @change="selectFile"
            />
            <v-card-text>
              <div class="text-body1 text-center my-2">
                <v-icon large color="primary">mdi-file-document-outline</v-icon>
                ここにドラッグ&ドロップ
              </div>

              <div class="text-body1 text-center my-2">または</div>

              <div class="text-body1 text-center my-2">
                <v-icon large color="primary"
                  >mdi-arrow-up-circle-outline</v-icon
                >
                ファイルを選択してアップロード
              </div>
            </v-card-text>
          </v-card>
          <div
            v-if="files.length"
            class="text-body1 text-left font-weight-bold mt-4"
          >
            登録するSDS
          </div>
          <div v-if="files.length" class="text-body1 text-left my-2">
            下記ファイルをアップロードしてよろしいですか？
          </div>
          <UploadFileTable
            v-if="files.length"
            :files="files"
            :is-all-checked="isCheckedAllFiles"
            @showPdf="showPdf"
            @updateTags="updateTags"
            @removeTag="removeTag"
            @checkedFileNames="handleCheckedFileNames"
          />
          <div v-if="files.length">
            <div class="text-body1 text-left my-2">全{{ files.length }}件</div>
            <div class="form my-4">
              <v-form ref="form" v-model="isValidForm">
                <SelectInTextField
                  class="department-select"
                  label="部署"
                  text-field-placeholder="部署を検索"
                  :select-list="
                    convertAnyListToSelectList(
                      selectableDepartments,
                      'uuid',
                      'name'
                    )
                  "
                  :select-value="selectedDepartments.map((d) => d.uuid)"
                  :current-filtered-items="
                    convertAnyListToSelectList(
                      selectedDepartments,
                      'uuid',
                      'name'
                    )
                  "
                  @handleInput="updateDepartments($event)"
                  @handleRemove="removeDepartment($event)"
                />
              </v-form>
              <div class="caution mt-8">
                <p>SDSに登録できるのは、自分が所属している部署のみです。</p>
                <p>
                  登録したい部署が選択できない場合は、ユーザーページから、自分が所属している部署を追加してください。
                </p>
              </div>
            </div>
            <div class="d-flex flex-row mb-2">
              <BaseButtonOutlined
                style="width: 150px"
                class="mr-2"
                text="キャンセル"
                :is-loading="isUploading"
                data-cy="upload-button-cancel"
                @click="reset"
              />

              <BaseButtonSubmit
                style="width: 150px"
                class=""
                text="登録"
                :is-loading="isUploading"
                data-cy="upload-button"
                :disabled="!isValidForm"
                @click="createFiles"
              />
            </div>
          </div>
          <div v-if="isUploading" class="text-body1 text-left my-2">
            {{ uploaded }} / {{ files.length }}件のファイルアップロード中
          </div>
        </div>

        <div
          :class="{
            'd-none': selectedPdfDisplayOption === 'none',
            'col-6': selectedPdfDisplayOption === 'default',
            'col-4': selectedPdfDisplayOption === 'min',
            'col-8': selectedPdfDisplayOption === 'max',
          }"
        >
          <PdfViewer
            v-if="selectedPdfDisplayOption != 'none'"
            :pdf="pdfBlob"
            :file-name="pdfFile.name"
            :pdpage-scalef-app="pdpageScalefApp"
          >
          </PdfViewer>
        </div>
      </div>
      <v-dialog :value="uploadDialog" width="550">
        <v-card>
          <v-card-title class="text-h5 lighten-2">
            （エラー）ファイルをご確認ください
          </v-card-title>

          <v-card-text>
            <p>
              アップロードできるファイル容量は、1ファイルあたり最大10MBです。
              <br />アップロードできるファイル数の上限は50件までです。
            </p>
          </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="closeUploadDialog">
              キャンセル
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>
      <BaseBottomSheet :show="!!(files.length && checkedFileNames.length)">
        <div>
          <v-dialog
            v-model="isShowFilesTagOperationDialog"
            scrollable
            width="500"
          >
            <template #activator="{ on, attrs }">
              <v-btn class="mr-5" v-bind="attrs" v-on="on">一括タグ編集</v-btn>
            </template>
            <v-card>
              <v-card-title class="text-h5 grey lighten-2"
                >選択中のSDSに一括でタグをつける</v-card-title
              >
              <v-text-field
                v-model="searchTagKeyword"
                prepend-inner-icon="mdi-magnify"
                outlined
                hide-details
                class="ma-3 mb-0"
                dense
                placeholder="タグを検索"
              />
              <v-card-text class="pa-3" style="max-height: 240px">
                <div
                  v-for="tag in filteredTags"
                  :key="tag.id"
                  class="d-flex align-center pb-2"
                >
                  <v-checkbox
                    :id="tag.id.toString()"
                    :input-value="isCheckedTag(tag)"
                    class="ma-0"
                    hide-details
                    @change="updateSelectedFilesTempTags(tag, $event)"
                  />
                  <label :for="tag.id.toString()">
                    <TagChip :tag="tag" is-label class="mt-1" />
                  </label>
                </div>
              </v-card-text>
              <v-divider />
              <v-card-actions class="justify-end">
                <v-btn
                  color="grey"
                  class="font-weight-bold"
                  text
                  @click="isShowFilesTagOperationDialog = false"
                >
                  キャンセル
                </v-btn>
                <v-btn
                  color="primary"
                  class="font-weight-bold"
                  text
                  @click="updateSelectedFilesTags"
                >
                  実行する
                </v-btn>
              </v-card-actions>
            </v-card>
          </v-dialog>
          <span class="white--text mr-5 text-body-2"
            >このページ内の<b>{{ checkedFileNames.length }}件</b
            >{{
              files.length === checkedFileNames.length ? 'のすべて' : ''
            }}が選択されています。</span
          >
          <v-btn
            :disabled="files.length === checkedFileNames.length"
            color="secondary"
            style="color: #057857"
            @click="isCheckedAllFiles = true"
            ><b>{{ `${files.length}件` }}</b
            >すべて選択</v-btn
          >
        </div>
      </BaseBottomSheet>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { CreateCompanySdsRequestUnit } from '@/interfaces/api/general/company';
import { Department } from '@/interfaces/model/general/department';
import { MAX_FILE_SIZE } from '@/lib/constant';
import { convertAnyListToSelectList, pdfDisplayOptions } from '@/lib/formItem';
import { SYMBOL_REGEX, patternExtractFileExtension } from '@/lib/regex';
import router from '@/router';
import { store } from '@/store/index';
import {
  dispatchCreateCompanySdses,
  dispatchGetCompanySdsesCount,
  dispatchGetGcsSignedUrl,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import {
  commitAddNotification,
  commitSetCompany,
} from '@/store/main/mutations';
import BaseButtonOutlined from '@/views/base/BaseButtonOutlined.vue';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import PdfViewer from '@/views/dashboard/PdfViewer.vue';
import UploadFileTable from '@/views/pages/sdsUpload/UploadFileTable.vue';
import { useDepartmentComposable } from '@/composables/useDepartment';
import { usePermissionComposable } from '@/composables/usePermission';
import { Tag } from '@/interfaces/model/general/tag';
import * as pdfjsLib from 'pdfjs-dist/legacy/build/pdf';
import UUID from 'uuidjs';
import { computed, onMounted, reactive, ref, watch } from 'vue';
import PdfjsWorkerUrl from 'file-loader?esModule=false&name=[name].[contenthash].js!pdfjs-dist/legacy/build/pdf.worker.min.js';
import SelectInTextField from '@/components/SelectInTextField.vue';
import BaseBottomSheet from '@/views/base/BaseBottomSheet.vue';
import { useTagComposable } from '@/composables/useTag';
import TagChip from '@/components/TagChip.vue';

const { tags, getCompanyTag } = useTagComposable();

const PdfjsWorker = () => {
  return new Worker(PdfjsWorkerUrl);
};

pdfjsLib.GlobalWorkerOptions.workerPort = new PdfjsWorker();

const { companyDepartments, getCompanyDepartments, ownDepartments } =
  useDepartmentComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

export interface FileWithTag extends File {
  tags: Tag[];
}

interface UploadFile {
  lastModified: number;
  lastModifiedDate: unknown;
  name: string;
  size: number;
  type: string;
  webkitRelativePath: string;
}

const helpPageUrl = process.env.VUE_APP_SERVICE_HELP_DOCUMENT;
const selectedPdfDisplayOption = ref<string>('none');
const pdfBlob = ref<string>('');
const files = ref<Array<FileWithTag>>([]);
const fileMetas = ref<Array<CreateCompanySdsRequestUnit>>([]);
const input = ref<null | HTMLInputElement>(null);
const isUploading = ref<boolean>(false);
const uploaded = ref<number>(0);
const isCheckedAllFiles = ref<boolean>(false);
const checkedFileNames = ref<string[]>([]);
const isShowFilesTagOperationDialog = ref<boolean>(false);
const searchTagKeyword = ref<string>('');
const tempSelectedTags = ref<Tag[]>([]);

const pdfFile = reactive<UploadFile>({
  lastModified: 0,
  lastModifiedDate: {},
  size: 0,
  name: '',
  type: '',
  webkitRelativePath: '',
});

const uploadDialog = ref<boolean>(false);
const alertMessages = ref<Array<string>>([]);
const alertVisible = ref<boolean>(false);
const isValidForm = ref<boolean>(false);
const selectableDepartments = computed(() => {
  return hasPermission(P.SDS_EDIT_OTHER_DEPARTMENT)
    ? companyDepartments.value
    : ownDepartments.value;
});

const selectedDepartments = ref<Department[]>([...ownDepartments.value]);

const showPdf = async (file): Promise<void> => {
  pdfFile.name = file.name;

  const reader = new FileReader();
  reader.readAsDataURL(file);
  reader.onload = function () {
    pdfBlob.value = reader.result as string;
  };

  selectedPdfDisplayOption.value = 'max';
};

const handleCheckedFileNames = (fileNames: string[]): void => {
  checkedFileNames.value = fileNames;
  isCheckedAllFiles.value =
    checkedFileNames.value.length === files.value.length;
};

const getTargetFileIndex = (fileName: string): number => {
  return fileMetas.value.findIndex((meta) => meta.filename === fileName);
};

const isCheckedTag = (tag: Tag): boolean =>
  tempSelectedTags.value.some((t) => t.id === tag.id);

const filteredTags = computed(() => {
  const searchedTags = tags.value.filter((tag) =>
    tag.name.toLowerCase().includes(searchTagKeyword.value.toLowerCase())
  );
  return searchTagKeyword.value.length ? searchedTags : tags.value;
});

const updateSelectedFilesTempTags = (tag: Tag, isAdd: boolean): void => {
  isAdd
    ? (tempSelectedTags.value = [...tempSelectedTags.value, tag])
    : (tempSelectedTags.value = tempSelectedTags.value.filter(
        (t) => t.id !== tag.id
      ));
};

const updateTags = (tags: Tag[], fileName: string): void => {
  const targetFileIndex = getTargetFileIndex(fileName);

  if (0 <= targetFileIndex) {
    fileMetas.value[targetFileIndex].tags = tags;
    files.value[targetFileIndex].tags = tags;

    // filesの変更を検知させる
    files.value = [...files.value];
  }
};

const updateSelectedFilesTags = (): void => {
  checkedFileNames.value.forEach((fileName) => {
    updateTags(tempSelectedTags.value, fileName);
  });
  isShowFilesTagOperationDialog.value = false;
};

const removeTag = (tagId: number, fileName: string): void => {
  const targetFileIndex = getTargetFileIndex(fileName);

  if (0 <= targetFileIndex) {
    fileMetas.value[targetFileIndex].tags = fileMetas.value[
      targetFileIndex
    ].tags.filter((tag) => tag.id !== tagId);
    files.value[targetFileIndex].tags = files.value[
      targetFileIndex
    ].tags.filter((tag) => tag.id !== tagId);

    // filesの変更を検知させる
    files.value = [...files.value];
  }
};

const updateDepartments = (departmentIds: string[]): void => {
  selectedDepartments.value = departmentIds.map((id) => ({
    uuid: id,
    name: selectableDepartments.value.find((d) => d.uuid === id)?.name || '',
  }));
};

const removeDepartment = (departmentId: string): void => {
  selectedDepartments.value = selectedDepartments.value.filter(
    (d) => d.uuid !== departmentId
  );
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayOption.value == 'max' ? 'page-width' : 'page-fit';
});

const clickForm = (): void => {
  input.value?.click();
};

const replaceFileName = (name: string): string => {
  const extension = name.split('.').pop();
  const fileNameWithoutExtension = name.replace(
    patternExtractFileExtension,
    ''
  );
  const newFileName = `${fileNameWithoutExtension.replace(
    SYMBOL_REGEX,
    '_'
  )}.${extension}`;
  return newFileName;
};

const isPDFEncrypted = (file: File): Promise<boolean> => {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = function (event) {
      const pdfData = new Uint8Array(event.target.result as ArrayBuffer);

      // pdf.jsにPDFデータをセット
      const loadingTask = pdfjsLib.getDocument({ data: pdfData });

      loadingTask.onPassword = () => {
        resolve(true); // PDF is password protected
      };

      loadingTask.promise
        .then(() => {
          resolve(false); // PDF is not password protected
        })
        .catch((error) => {
          reject(error); // An error occurred
        });
    };

    reader.onerror = function (error) {
      reject(error);
    };

    reader.readAsArrayBuffer(file);
  });
};

const showUploadDialog = () => {
  uploadDialog.value = true;
};

const closeUploadDialog = () => {
  uploadDialog.value = false;
};

const reset = (): void => {
  files.value.splice(0);
  pdfBlob.value = '';
  selectedPdfDisplayOption.value = 'none';
  selectedDepartments.value = [...ownDepartments.value];
  checkedFileNames.value = [];
};

const selectFile = async (e: Event): Promise<void> => {
  let targetFiles: Array<File> = [];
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
  // ドラッグ&ドロップの処理
  if (e instanceof DragEvent && e.dataTransfer && e.dataTransfer.files.length) {
    targetFiles = Array.from(e.dataTransfer.files);
  }

  // クリックしてアップロードする処理
  if (
    e.target &&
    (e.target as HTMLInputElement).files &&
    (e.target as HTMLInputElement).files.length
  ) {
    targetFiles = Array.from((e.target as HTMLInputElement).files);
  }

  let res = targetFiles.filter((file: FileWithTag) => {
    // アップロードバイト上限
    if (file.size > MAX_FILE_SIZE) return showUploadDialog();
    return file.size <= MAX_FILE_SIZE;
  });

  //  アップロード数上限
  if (res.length > 50) return showUploadDialog();
  res = res.filter((file: FileWithTag) => {
    return file.name.split('.').pop()?.toLocaleLowerCase() == 'pdf';
  });

  // PDFが暗号化されているかどうかを確認する
  alertVisible.value = false;
  alertMessages.value = [];
  for (const file of res) {
    try {
      const isEncrypted = await isPDFEncrypted(file);
      if (isEncrypted) {
        alertMessages.value.push(
          `${file.name} はパスワードで保護されています。`
        );
      }
    } catch (error) {
      console.error(`Failed to check ${file.name}`, error);
    }
  }

  if (alertMessages.value.length > 0) {
    alertVisible.value = true;
    return;
  }

  const metas: Array<CreateCompanySdsRequestUnit> = res.map(
    (file: FileWithTag) => {
      const timestamp = Math.floor(Date.now() / 1000);

      const obj: CreateCompanySdsRequestUnit = {
        sds_uuid: UUID.generate(),
        filename: file.name,
        replaced_name: replaceFileName(file.name),
        timestamp: timestamp,
        upload_filename: `${timestamp}.${file.name}`,
        gcs_signed_url: '',
        note: '',
        tags: [],
      };
      return obj;
    }
  );
  files.value.splice(0);
  files.value.push(...res);
  fileMetas.value.splice(0);
  fileMetas.value.push(...metas);
};

interface Metadata {
  sds_uuid: string;
  timestamp: number;
}

const createFiles = async () => {
  if (!files.value.length) {
    return;
  }
  isUploading.value = true;
  try {
    const res = await dispatchGetGcsSignedUrl(store, {
      companyId: store.state.main.company.uuid,
      sdsList: fileMetas.value,
    });

    const uploadFile = async (file: File, url: string, metadata: Metadata) => {
      await fetch(url, {
        headers: {
          'x-goog-meta-sds_uuid': metadata.sds_uuid,
          'x-goog-meta-timestamp': metadata.timestamp,
          'x-goog-meta-company_id': store.state.main.company.uuid,
        },
        method: 'PUT',
        body: file,
      });
      uploaded.value++;
    };

    const gcsPromises = files.value.map((file, index) => {
      const url = res.data[index].gcs_signed_url;
      const metadata = res.data[index];
      return uploadFile(file, url, metadata);
    });

    await Promise.all(gcsPromises);

    await dispatchCreateCompanySdses(store, {
      companyId: store.state.main.company.uuid,
      departmentIdList: selectedDepartments.value.map((d) => d.uuid),
      sdsList: fileMetas.value,
    });

    commitAddNotification(store, {
      content:
        'SDSファイルを受け付けました。結果が表示されるまで少々お待ちください。',
      color: 'success',
    });

    router.push({ name: 'sdsList' });
  } catch (e) {
    console.log(e);
  } finally {
    isUploading.value = false;
  }
};

const fetchCompanySdsesCount = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: store.state.main.company.uuid,
    data: {
      keyword: '',
    },
  });
  if (res) {
    commitSetCompany(store, {
      ...readCompany(store),
      uploaded_file_number: res.data.total,
    });
  }
};

watch(isShowFilesTagOperationDialog, () => {
  if (!isShowFilesTagOperationDialog.value) {
    tempSelectedTags.value = [];
  }
});

onMounted((): void => {
  input.value;
  getCompanyDepartments();
  fetchCompanySdsesCount();
  getCompanyTag();
});
</script>
<style scoped lang="scss">
.form {
  display: flex;
  flex-wrap: wrap;
}

.department-select {
  min-width: 280px;
}

.caution {
  margin-left: 16px;
  font-size: 12px;

  p {
    margin-bottom: 0;
  }
}
</style>
