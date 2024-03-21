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
      <div class="d-flex flex-row align-center" v-if="pdfBlob">
        <v-spacer></v-spacer>
        <div
          class="d-flex flex-row align-center text-center pdf-display-selector"
        >
          <v-subheader class="text-no-wrap">PDFの表示</v-subheader>
          <v-select
            class="custom-form-item overflow-visible"
            :items="pdfDisplayOptions"
            item-text="name"
            item-value="value"
            v-model="selectedPdfDisplayOption"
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
            class="mt-2"
            color="secondary"
            outlined
            width="100%"
            v-if="!files.length"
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
            class="text-body1 text-left font-weight-bold mt-4"
            v-if="!files.length"
          >
            PDFをアップロード
          </div>
          <div class="text-body1 text-left my-2" v-if="!files.length">
            <v-icon color="black">mdi-alert</v-icon>
            PDFは複数件まとめてアップロードできます。
          </div>
          <v-card
            class="my-4"
            outlined
            width="100%"
            style="border: dashed #057857; cursor: pointer"
            @dragover.prevent
            @drop.prevent="selectFile"
            @click.stop="clickForm"
            v-if="!files.length"
          >
            <input
              ref="input"
              type="file"
              style="display: none"
              multiple
              accept="application/pdf"
              @change="selectFile"
              data-cy="file-input"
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
            class="text-body1 text-left font-weight-bold mt-4"
            v-if="files.length"
          >
            登録するSDS
          </div>
          <div class="text-body1 text-left my-2" v-if="files.length">
            下記ファイルをアップロードしてよろしいですか？
          </div>
          <UploadFileTable
            v-if="files.length"
            :files="files"
            :isChange="isChange"
            @update:files="(val) => (files = val)"
            @showPdf="showPdf"
            @addTag="addTag"
          />
          <div v-if="files.length">
            <div class="text-body1 text-left my-2">全{{ files.length }}件</div>
            <div class="form my-4">
              <v-form ref="form" v-model="isValidForm">
                <v-autocomplete
                  style="width: 308px"
                  :rules="[]"
                  :items="userDepartments"
                  :value="selectedDepartments"
                  @input="selectedDepartments = $event"
                  label="担当部署"
                  dense
                  outlined
                  item-text="name"
                  item-value="uuid"
                  multiple
                  return-object
                  clearable
                ></v-autocomplete>
              </v-form>
              <div class="caution">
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
                @click="reset"
                :isLoading="isUploading"
                dataCy="upload-button-cancel"
              />

              <BaseButtonSubmit
                style="width: 150px"
                class=""
                text="登録"
                @click="createFiles"
                :isLoading="isUploading"
                dataCy="upload-button"
                :disabled="!isValidForm"
              />
            </div>
          </div>
          <div v-if="isUploading" class="text-body1 text-left my-2">
            {{ uploaded }} / {{ files.length }}件のファイルアップロード中
          </div>
        </div>

        <div
          v-bind:class="{
            'd-none': selectedPdfDisplayOption === 'none',
            'col-6': selectedPdfDisplayOption === 'default',
            'col-4': selectedPdfDisplayOption === 'min',
            'col-8': selectedPdfDisplayOption === 'max',
          }"
        >
          <PdfViewer
            v-if="selectedPdfDisplayOption != 'none'"
            :pdf="pdfBlob"
            :fileName="pdfFile.name"
            :pdpageScalefApp="pdpageScalefApp"
          >
          </PdfViewer>
        </div>

        <div
          v-bind:class="{
            'd-none': !openTagEditDialog,
            'col-4': openTagEditDialog,
          }"
        >
          <TagOption
            v-if="openTagEditDialog"
            @closebutton="closeTagEdit"
            @submitTag="submitTag"
            :file.sync="fileMetas[idSelect]"
          />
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
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { CreateCompanySdsRequestUnit } from '@/interfaces/api/general/company';
import { Department } from '@/interfaces/model/general/department';
import { MAX_FILE_SIZE } from '@/lib/constant';
import { pdfDisplayOptions } from '@/lib/formItem';
import { SYMBOL_REGEX, patternExtractFileExtension } from '@/lib/regex';
import router from '@/router';
import { store } from '@/store/index';
import {
  dispatchCreateCompanySdses,
  dispatchGetCompanySdsesCount,
  dispatchGetGcsSignedUrl,
} from '@/store/main/actionsMain';
import {
  readCompany,
  readDepartments,
  readUserProfile,
} from '@/store/main/getters';
import {
  commitAddNotification,
  commitSetCompany,
} from '@/store/main/mutations';
import BaseButtonOutlined from '@/views/components/base/BaseButtonOutlined.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import TagOption from '@/views/components/views/dashboard/TagOption.vue';
import UploadFileTable, {
  UploadFile,
} from '@/views/components/views/dashboard/UploadFileTable.vue';
import { useDepartmentComposable } from '@/views/composables/main/general/useDepartment';
import { useTagComposable } from '@/views/composables/main/general/useTag';
import { TagResponse } from '@/interfaces/model/general/tag';
import * as pdfjs from 'pdfjs-dist/legacy/build/pdf';
import UUID from 'uuidjs';
import { computed, onMounted, reactive, ref } from 'vue';

const { getCompanyTag } = useTagComposable();
const PdfjsWorker = require('worker-loader?esModule=false&filename=[name].[contenthash].js!pdfjs-dist/legacy/build/pdf.worker.js');
pdfjs.GlobalWorkerOptions.workerPort = new PdfjsWorker();

const { getCompanyDepartments } = useDepartmentComposable();

interface FileWithTag extends File {
  tags: TagResponse[];
}

const helpPageUrl = process.env.VUE_APP_SERVICE_HELP_DOCUMENT;
const selectedPdfDisplayOption = ref<string>('none');
const openTagEditDialog = ref<boolean>(false);
const pdfBlob = ref<string>('');
const files = ref<Array<FileWithTag>>([]);
const fileMetas = ref<Array<CreateCompanySdsRequestUnit>>([]);
const input = ref<null | HTMLInputElement>(null);
const isUploading = ref<boolean>(false);
const uploaded = ref<number>(0);
const idSelect = ref<number>(0);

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
const userDepartments = computed(() => {
  const userDepartmentUuidList = readUserProfile(store).departments.map(
    (d) => d.uuid
  );
  const companyDepartments = readDepartments(store);
  return companyDepartments.filter((d) =>
    userDepartmentUuidList.includes(d.uuid)
  );
});
const selectedDepartments = ref<Department[]>([...userDepartments.value]);
const isChange = ref<number>(0);

const showPdf = async (file): Promise<void> => {
  pdfFile.name = file.name;

  const reader = new FileReader();
  reader.readAsDataURL(file);
  reader.onload = function () {
    pdfBlob.value = reader.result as string;
  };

  selectedPdfDisplayOption.value = 'max';
};

const addTag = async (file): Promise<void> => {
  const index = fileMetas.value.findIndex(
    (meta) => meta.filename === file.name
  );
  if (index !== -1) {
    idSelect.value = index;
  }
  openTagEditDialog.value = true;
};

const closeTagEdit = async (): Promise<void> => {
  openTagEditDialog.value = false;
};

const submitTag = async (): Promise<void> => {
  openTagEditDialog.value = false;

  for (const fileMeta of fileMetas.value) {
    const index = files.value.findIndex(
      (file) => file.name === fileMeta.filename
    );
    if (index !== -1) {
      const file = files.value[index];
      if (fileMeta.tags.length > 0) {
        file.tags = [];
        fileMeta.tags.forEach((tag) => {
          if (!file.tags.some((existingTag) => existingTag.id === tag.id)) {
            file.tags.push(tag);
          }
        });
      } else {
        file.tags = [];
      }
      files.value[index] = file;
    }
  }
  isChange.value += 1;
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

      loadingTask.onPassword = (updatePassword, reason) => {
        resolve(true); // PDF is password protected
      };

      loadingTask.promise
        .then((pdf) => {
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

const selectFile = async (e): Promise<void> => {
  let targetFiles: Array<any> = [];
  if (!e?.dataTransfer?.files?.length && !e?.target?.files?.length) {
    return;
  }
  // ドラッグ&ドロップの処理
  if (e?.dataTransfer?.files?.length) {
    targetFiles = [...e?.dataTransfer?.files] as Array<any>;
  }

  // クリックしてアップロードする処理
  if (e?.target?.files?.length) {
    targetFiles = [...e?.target?.files] as Array<any>;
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
  selectedDepartments.value = [...userDepartments.value];
};

const createFiles = async () => {
  if (!files.value.length) {
    return;
  }
  isUploading.value = true;
  try {
    const res: any = await dispatchGetGcsSignedUrl(store, {
      companyId: store.state.main.company.uuid,
      sdsList: fileMetas.value,
    });
    const gcsPromises = files.value.map((file, index) => {
      return new Promise(async (resolve) => {
        const body = files.value[index];
        const url: any = res.data[index].gcs_signed_url;
        const metadata = res.data[index];
        await fetch(url, {
          headers: {
            'x-goog-meta-sds_uuid': metadata.sds_uuid,
            'x-goog-meta-timestamp': metadata.timestamp,
            'x-goog-meta-company_id': store.state.main.company.uuid,
          },
          method: 'PUT',
          body: body,
        });
        resolve(uploaded.value++);
      });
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
    keyword: '',
  });
  if (res) {
    commitSetCompany(store, {
      ...readCompany(store),
      uploaded_file_number: res.data.total,
    });
  }
};

onMounted((): void => {
  input.value;
  getCompanyDepartments();
  fetchCompanySdsesCount();
});
</script>
<style scoped lang="scss">
.form {
  display: flex;
  flex-wrap: wrap;
}
.caution {
  margin-left: 16px;
  font-size: 12px;
  p {
    margin-bottom: 0;
  }
}
</style>
```
