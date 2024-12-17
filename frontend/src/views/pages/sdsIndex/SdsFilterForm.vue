<template>
  <v-expand-transition v-if="isOpen">
    <div class="filter-pane">
      <v-sheet class="pa-5" rounded="lg">
        <v-card-title class="d-flex justify-start">
          <span class="py-1 rounded accent-font"
            ><v-icon>mdi-filter</v-icon> フィルター</span
          >
        </v-card-title>
        <v-card-text>
          <v-row>
            <v-col cols="3" class="p-2">
              <span class="subtitle-2">SDS名</span>
              <v-text-field
                :value="formFilterParams.sdsName"
                class="pt-2 pb-2"
                type="plain"
                outlined
                dense
                @input="handleChangeInput('sdsName', $event)"
              />
            </v-col>
            <v-col cols="3" class="p-2">
              <span class="subtitle-2">製品名</span>
              <v-text-field
                :value="formFilterParams.productName"
                class="pt-2 pb-2"
                type="plain"
                outlined
                dense
                @input="handleChangeInput('productName', $event)"
              />
            </v-col>
            <v-col cols="3" class="p-2">
              <span class="subtitle-2">SDS改訂日</span>
              <div class="d-flex pt-2 pb-2" style="height: 48px">
                <span class="subtitle-2 pt-1">開始</span>
                <v-dialog
                  ref="dialog"
                  v-model="isOpenRevisedAtStartDatePicker"
                  width="290px"
                >
                  <template #activator="{ on, attrs }">
                    <v-text-field
                      :value="formFilterParams.revisedAtStartDate"
                      append-icon="mdi-calendar"
                      v-bind="attrs"
                      outlined
                      dense
                      clearable
                      readonly
                      class="ml-2 h-10"
                      v-on="on"
                      @change="handleCloseDatePicker"
                      @click:clear="
                        handleChangeInput('revisedAtStartDate', null)
                      "
                    />
                  </template>
                  <v-date-picker
                    :value="formFilterParams.revisedAtStartDate"
                    no-title
                    dense
                    locale="ja-jp"
                    :max="formFilterParams.revisedAtEndDate"
                    @change="handleChangeInput('revisedAtStartDate', $event)"
                  >
                    <v-spacer></v-spacer>
                    <v-btn text color="primary" @click="handleCloseDatePicker"
                      >OK</v-btn
                    >
                  </v-date-picker>
                </v-dialog>
              </div>
              <div class="d-flex pt-2 pb-2">
                <span class="subtitle-2 pt-1">終了</span>
                <v-dialog
                  ref="dialog"
                  v-model="isOpenRevisedAtEndDatePicker"
                  width="290px"
                >
                  <template #activator="{ on, attrs }">
                    <v-text-field
                      :value="formFilterParams.revisedAtEndDate"
                      append-icon="mdi-calendar"
                      v-bind="attrs"
                      outlined
                      dense
                      clearable
                      readonly
                      class="ml-2 h-10"
                      v-on="on"
                      @change="handleCloseDatePicker"
                      @click:clear="handleChangeInput('revisedAtEndDate', null)"
                    ></v-text-field>
                  </template>
                  <v-date-picker
                    :value="formFilterParams.revisedAtEndDate"
                    no-title
                    dense
                    locale="ja-jp"
                    :min="formFilterParams.revisedAtStartDate"
                    @change="handleChangeInput('revisedAtEndDate', $event)"
                  >
                    <v-spacer></v-spacer>
                    <v-btn text color="primary" @click="handleCloseDatePicker"
                      >OK</v-btn
                    >
                  </v-date-picker>
                </v-dialog>
              </div>
            </v-col>
            <v-col cols="3" class="p-2">
              <span class="subtitle-2">PDFアップロード日</span>
              <div class="d-flex pt-2 pb-2" style="height: 48px">
                <span class="subtitle-2 pt-1">開始</span>
                <v-dialog
                  ref="dialog1"
                  v-model="isOpenCreatedAtStartDatePicker"
                  width="290px"
                >
                  <template #activator="{ on, attrs }">
                    <v-text-field
                      :value="formFilterParams.createdAtStartDate"
                      append-icon="mdi-calendar"
                      readonly
                      v-bind="attrs"
                      outlined
                      dense
                      clearable
                      class="ml-2 h-10"
                      v-on="on"
                      @change="handleCloseDatePicker"
                      @click:clear="
                        handleChangeInput('createdAtStartDate', null)
                      "
                    ></v-text-field>
                  </template>
                  <v-date-picker
                    :value="formFilterParams.createdAtStartDate"
                    no-title
                    dense
                    locale="ja-jp"
                    :max="formFilterParams.createdAtEndDate"
                    @change="handleChangeInput('createdAtStartDate', $event)"
                  >
                    <v-spacer></v-spacer>
                    <v-btn text color="primary" @click="handleCloseDatePicker"
                      >OK</v-btn
                    >
                  </v-date-picker>
                </v-dialog>
              </div>
              <div class="d-flex pt-2 pb-2" style="height: 48px">
                <span class="subtitle-2 pt-1">終了</span>
                <v-dialog
                  ref="dialog1"
                  v-model="isOpenCreatedAtEndDatePicker"
                  width="290px"
                >
                  <template #activator="{ on, attrs }">
                    <v-text-field
                      :value="formFilterParams.createdAtEndDate"
                      append-icon="mdi-calendar"
                      readonly
                      v-bind="attrs"
                      outlined
                      dense
                      clearable
                      class="ml-2 h-10"
                      v-on="on"
                      @change="handleCloseDatePicker"
                      @click:clear="handleChangeInput('createdAtEndDate', null)"
                    ></v-text-field>
                  </template>
                  <v-date-picker
                    :value="formFilterParams.createdAtEndDate"
                    no-title
                    dense
                    locale="ja-jp"
                    :min="formFilterParams.createdAtStartDate"
                    @change="handleChangeInput('createdAtEndDate', $event)"
                  >
                    <v-spacer></v-spacer>
                    <v-btn text color="primary" @click="handleCloseDatePicker"
                      >OK</v-btn
                    >
                  </v-date-picker>
                </v-dialog>
              </div>
            </v-col>
            <v-col cols="3" class="p-2">
              <span class="subtitle-2">製品コード</span>
              <v-text-field
                :value="formFilterParams.productCode"
                class="pt-2 pb-2"
                type="plain"
                outlined
                dense
                @input="handleChangeInput('productCode', $event)"
              />
            </v-col>
            <v-col cols="3" class="p-2">
              <span class="subtitle-2">製造者</span>
              <v-text-field
                :value="formFilterParams.manufacturerName"
                class="pt-2 pb-2"
                type="plain"
                outlined
                dense
                @input="handleChangeInput('manufacturerName', $event)"
              />
            </v-col>
          </v-row>
          <v-row>
            <v-col cols="3">
              <SelectStatus
                :select-list="statusOptions"
                :select-value="formFilterParams.statusGroupId"
                :current-filtered-status="currentFilterStatus"
                @handleInput="handleChangeInput('statusGroupId', $event)"
                @handleRemove="removeItem('statusGroupId', $event)"
              />
            </v-col>
            <v-col cols="3">
              <SelectInTextField
                label="アップロードユーザー"
                :select-list="userOptions"
                :select-value="formFilterParams.uploadUsers"
                :current-filtered-items="currentFilteredUsers"
                @handleInput="handleChangeInput('uploadUsers', $event)"
                @handleRemove="removeItem('uploadUsers', $event)"
              />
            </v-col>
            <v-col cols="3">
              <SelectTags
                :selected-tag-ids="props.formFilterParams.tagIds"
                @updateTags="handleChangeInput('tagIds', $event)"
              />
            </v-col>
            <v-col cols="3">
              <SelectInTextField
                label="部署"
                :select-list="departmentOptions"
                :select-value="formFilterParams.departmentUuids"
                :current-filtered-items="currentFilteredDepartments"
                @handleInput="handleChangeInput('departmentUuids', $event)"
                @handleRemove="removeItem('departmentUuids', $event)"
              />
            </v-col>
          </v-row>
          <v-row>
            <v-col>
              <v-checkbox
                :input-value="formFilterParams.isLatestOnly"
                @change="handleChangeInput('isLatestOnly', $event)"
              >
                <template #label>
                  <div class="grey--text text--darken-4">
                    同一判定された商品のSDSは最新版のみ表示する
                  </div>
                </template>
              </v-checkbox>
            </v-col>
          </v-row>
        </v-card-text>
        <v-card-actions class="justify-end">
          <v-btn color="cancel" text @click="onClose">閉じる</v-btn>
          <v-btn color="primary" text @click="onApplyFilter">適用する</v-btn>
        </v-card-actions>
      </v-sheet>
    </div>
  </v-expand-transition>
</template>

<script lang="ts" setup>
import SelectStatus from '@/components/SelectStatus.vue';
import SelectTags from '@/components/SelectTags.vue';
import SelectInTextField from '@/components/SelectInTextField.vue';
import {
  UseSdsFilter,
  SdsesFilterParamsKeys,
  SdsesFilterParamsValue,
} from '@/composables/useSdsFilter';
import { computed, ref, UnwrapRef } from 'vue';

type Props = {
  onApplyFilter: () => void;
  onClose: () => void;
  isOpen: boolean;
  formFilterParams: UnwrapRef<UseSdsFilter['formFilterParams']>;
  statusOptions: UnwrapRef<UseSdsFilter['statusOptions']>;
  userOptions: UnwrapRef<UseSdsFilter['userOptions']>;
  tagOptions: UnwrapRef<UseSdsFilter['tagOptions']>;
  departmentOptions: UnwrapRef<UseSdsFilter['departmentOptions']>;
};

type FilterKey = Extract<
  SdsesFilterParamsKeys,
  'statusGroupId' | 'uploadUsers' | 'departmentUuids'
>;

const props = defineProps<Props>();

const emits = defineEmits<{
  (
    e: 'update',
    key: SdsesFilterParamsKeys,
    value: SdsesFilterParamsValue
  ): void;
}>();

const isOpenRevisedAtStartDatePicker = ref<boolean>(false);
const isOpenRevisedAtEndDatePicker = ref<boolean>(false);
const isOpenCreatedAtStartDatePicker = ref<boolean>(false);
const isOpenCreatedAtEndDatePicker = ref<boolean>(false);

const handleCloseDatePicker = () => {
  isOpenRevisedAtStartDatePicker.value = false;
  isOpenRevisedAtEndDatePicker.value = false;
  isOpenCreatedAtStartDatePicker.value = false;
  isOpenCreatedAtEndDatePicker.value = false;
};

const handleChangeInput = (
  key: SdsesFilterParamsKeys,
  value: SdsesFilterParamsValue
) => {
  emits('update', key, value);
};

const currentFilterStatus = computed(() =>
  props.statusOptions
    .filter((s) => props.formFilterParams.statusGroupId.includes(s.value))
    .filter(
      (option, index, self) =>
        index === self.findIndex((o) => o.value === option.value)
    )
);

const currentFilteredUsers = computed(() =>
  props.userOptions.filter((u) =>
    props.formFilterParams.uploadUsers.includes(u.value)
  )
);

const currentFilteredDepartments = computed(() =>
  props.departmentOptions.filter((d) =>
    props.formFilterParams.departmentUuids.includes(d.value)
  )
);

const filterType = (key: FilterKey) => {
  switch (key) {
    case 'statusGroupId':
      return currentFilterStatus.value;
    case 'uploadUsers':
      return currentFilteredUsers.value;
    case 'departmentUuids':
      return currentFilteredDepartments.value;
    default:
      return [];
  }
};

const removeItem = (key: FilterKey, value: SdsesFilterParamsValue) => {
  const filterValue = filterType(key);
  if (!filterValue.length) {
    return;
  }
  handleChangeInput(
    key,
    filterValue.filter((item) => item.value !== value).map((item) => item.value)
  );
};
</script>

<style scoped lang="scss">
.export-btn {
  font-weight: 700;
}
</style>
