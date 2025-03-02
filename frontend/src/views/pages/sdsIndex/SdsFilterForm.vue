<template>
  <v-expand-transition v-if="isOpen">
    <div class="filter-pane" data-cy="filter-pane">
      <v-sheet class="pa-5" rounded="lg">
        <v-card-title class="d-flex justify-start">
          <span class="py-1 rounded accent-font"
            ><v-icon>mdi-filter</v-icon> {{ $t(sharedMessages.filter) }}</span
          >
        </v-card-title>
        <v-card-text>
          <v-row>
            <v-col cols="3" class="p-2">
              <span class="subtitle-2">{{ $t(sharedMessages.sdsName) }}</span>
              <v-text-field
                :value="formFilterParams.sdsName"
                class="pt-2 pb-2"
                type="plain"
                outlined
                dense
                @input="handleChangeInput('sdsName', $event)"
              />
              <span class="subtitle-2">{{
                $t(sharedMessages.productCode)
              }}</span>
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
              <span class="subtitle-2">{{
                $t(sharedMessages.productName)
              }}</span>
              <v-text-field
                :value="formFilterParams.productName"
                class="pt-2 pb-2"
                type="plain"
                outlined
                dense
                @input="handleChangeInput('productName', $event)"
              />
              <span class="subtitle-2">{{
                $t(sharedMessages.manufacturers)
              }}</span>
              <v-text-field
                :value="formFilterParams.manufacturerName"
                class="pt-2 pb-2"
                type="plain"
                outlined
                dense
                @input="handleChangeInput('manufacturerName', $event)"
              />
            </v-col>
            <v-col cols="3" class="p-2">
              <span class="subtitle-2">{{
                $t(sharedMessages.sdsRevisedAt)
              }}</span>
              <div class="d-flex pt-2 pb-2" style="height: 48px">
                <span class="subtitle-2 pt-1">{{
                  $t(sharedMessages.from)
                }}</span>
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
                      @click:clear="handleChangeInput('revisedAtStartDate', '')"
                    />
                  </template>
                  <v-date-picker
                    :value="formFilterParams.revisedAtStartDate"
                    no-title
                    dense
                    :locale="locale"
                    :max="formFilterParams.revisedAtEndDate"
                    @change="handleChangeInput('revisedAtStartDate', $event)"
                  >
                    <v-spacer></v-spacer>
                    <v-btn
                      text
                      color="primary"
                      @click="handleCloseDatePicker"
                      >{{ $t(sharedMessages.ok) }}</v-btn
                    >
                  </v-date-picker>
                </v-dialog>
              </div>
              <div class="d-flex pt-2 pb-2">
                <span class="subtitle-2 pt-1">{{
                  $t(sharedMessages.until)
                }}</span>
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
                      @click:clear="handleChangeInput('revisedAtEndDate', '')"
                    ></v-text-field>
                  </template>
                  <v-date-picker
                    :value="formFilterParams.revisedAtEndDate"
                    no-title
                    dense
                    :locale="locale"
                    :min="formFilterParams.revisedAtStartDate"
                    @change="handleChangeInput('revisedAtEndDate', $event)"
                  >
                    <v-spacer></v-spacer>
                    <v-btn
                      text
                      color="primary"
                      @click="handleCloseDatePicker"
                      >{{ $t(sharedMessages.ok) }}</v-btn
                    >
                  </v-date-picker>
                </v-dialog>
              </div>
            </v-col>
            <v-col cols="3" class="p-2">
              <span class="subtitle-2">{{
                $t(sharedMessages.pdfUploadDate)
              }}</span>
              <div class="d-flex pt-2 pb-2" style="height: 48px">
                <span class="subtitle-2 pt-1">{{
                  $t(sharedMessages.from)
                }}</span>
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
                      @click:clear="handleChangeInput('createdAtStartDate', '')"
                    ></v-text-field>
                  </template>
                  <v-date-picker
                    :value="formFilterParams.createdAtStartDate"
                    no-title
                    dense
                    :locale="locale"
                    :max="formFilterParams.createdAtEndDate"
                    @change="handleChangeInput('createdAtStartDate', $event)"
                  >
                    <v-spacer></v-spacer>
                    <v-btn
                      text
                      color="primary"
                      @click="handleCloseDatePicker"
                      >{{ $t(sharedMessages.ok) }}</v-btn
                    >
                  </v-date-picker>
                </v-dialog>
              </div>
              <div class="d-flex pt-2 pb-2" style="height: 48px">
                <span class="subtitle-2 pt-1">{{
                  $t(sharedMessages.until)
                }}</span>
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
                      @click:clear="handleChangeInput('createdAtEndDate', '')"
                    ></v-text-field>
                  </template>
                  <v-date-picker
                    :value="formFilterParams.createdAtEndDate"
                    no-title
                    dense
                    :locale="locale"
                    :min="formFilterParams.createdAtStartDate"
                    @change="handleChangeInput('createdAtEndDate', $event)"
                  >
                    <v-spacer></v-spacer>
                    <v-btn
                      text
                      color="primary"
                      @click="handleCloseDatePicker"
                      >{{ $t(sharedMessages.ok) }}</v-btn
                    >
                  </v-date-picker>
                </v-dialog>
              </div>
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
                :label="$t(sharedMessages.uploadUser)"
                :select-list="userOptions"
                :selected-values="formFilterParams.uploadUsers"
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
                :label="$t(sharedMessages.departments)"
                :select-list="departmentOptions"
                :selected-values="formFilterParams.departmentUuids"
                :current-filtered-items="currentFilteredDepartments"
                @handleInput="handleChangeInput('departmentUuids', $event)"
                @handleRemove="removeItem('departmentUuids', $event)"
              />
            </v-col>
          </v-row>
          <v-row>
            <v-col cols="6">
              <SelectInTextField
                :label="$t(sharedMessages.checklist)"
                :select-list="dynamicListOptions"
                :select-value="formFilterParams.dynamicListIds"
                :current-filtered-items="currentFilteredDynamicLists"
                @handleInput="handleChangeInput('dynamicListIds', $event)"
                @handleRemove="removeItem('dynamicListIds', $event)"
              />
            </v-col>
          </v-row>
          <v-row>
            <v-divider class="mt-8 mb-3"></v-divider>
          </v-row>
          <v-row>
            <v-col class="d-flex align-center">
              <v-checkbox
                :input-value="formFilterParams.isLatestOnly"
                @change="handleChangeInput('isLatestOnly', $event)"
              />
              <div class="grey--text text--darken-4">
                {{ $t(sharedMessages.latestOnly) }}
              </div>
            </v-col>
          </v-row>
        </v-card-text>
        <v-card-actions class="justify-end">
          <v-btn color="cancel" text @click="onClose">{{
            $t(sharedMessages.close)
          }}</v-btn>
          <v-btn color="primary" text @click="onApplyFilter">{{
            $t(sharedMessages.apply)
          }}</v-btn>
        </v-card-actions>
      </v-sheet>
    </div>
  </v-expand-transition>
</template>

<script lang="ts" setup>
import { i18n } from '@/plugins/vue-i18n';
import SelectStatus from '@/components/SelectStatus.vue';
import SelectTags from '@/components/SelectTags.vue';
import SelectInTextField from '@/components/SelectInTextField.vue';
import {
  UseSdsFilter,
  SdsesFilterParamsKeys,
  SdsesFilterParamsValue,
} from '@/composables/useSdsFilter';
import { computed, ref, UnwrapRef } from 'vue';
import sharedMessages from '@/lib/shared-messages';
import { readUserLocale } from '@/store/main/getters';
import { store } from '@/store/index';

const locale = computed(() => readUserLocale(store));

const $t = i18n.t.bind(i18n);

type Props = {
  onApplyFilter: () => void;
  onClose: () => void;
  isOpen: boolean;
  formFilterParams: UnwrapRef<UseSdsFilter['formFilterParams']>;
  statusOptions: UnwrapRef<UseSdsFilter['statusOptions']>;
  userOptions: UnwrapRef<UseSdsFilter['userOptions']>;
  tagOptions: UnwrapRef<UseSdsFilter['tagOptions']>;
  departmentOptions: UnwrapRef<UseSdsFilter['departmentOptions']>;
  dynamicListOptions: UnwrapRef<UseSdsFilter['dynamicListOptions']>;
};

type FilterKey = Extract<
  SdsesFilterParamsKeys,
  'statusGroupId' | 'uploadUsers' | 'departmentUuids' | 'dynamicListIds'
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

const currentFilteredDynamicLists = computed(() =>
  props.dynamicListOptions.filter((c) =>
    props.formFilterParams.dynamicListIds.includes(c.value)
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
    case 'dynamicListIds':
      return currentFilteredDynamicLists.value;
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
