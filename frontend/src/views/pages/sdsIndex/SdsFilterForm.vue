<template>
  <v-expand-transition v-if="isOpen">
    <div class="filter-pane">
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
            </v-col>
            <v-col cols="3" class="p-2">
              <span class="subtitle-2">{{
                $t(sharedMessages.sdsRevisedAt)
              }}</span>
              <div class="d-flex pt-2 pb-2" style="height: 48px">
                <span class="subtitle-2 pt-1">{{
                  $t(sharedMessages.start)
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
                  $t(sharedMessages.end)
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
                  $t(sharedMessages.start)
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
                  $t(sharedMessages.end)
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
              <span class="subtitle-2">{{ $t(sharedMessages.status) }}</span>
              <v-select
                :value="formFilterParams.statusGroupId"
                :items="statusOptions"
                :label="statusSelectLabel"
                multiple
                @input="handleChangeInput('statusGroupId', $event)"
              >
                <template #selection="{ item }">
                  <v-chip :class="item.state" text-color="white" small>
                    {{ item.value }}
                  </v-chip>
                </template>
                <template #item="{ item, attrs, on }">
                  <v-list-item v-slot="{ active }" v-bind="attrs" v-on="on">
                    <v-list-item-action>
                      <v-checkbox :input-value="active"> </v-checkbox>
                    </v-list-item-action>
                    <v-list-item-content>
                      <v-list-item-title>
                        <v-chip :class="item.state" text-color="white" small>
                          {{ item.value }}
                        </v-chip>
                      </v-list-item-title>
                    </v-list-item-content>
                  </v-list-item>
                </template>
              </v-select>
            </v-col>
            <v-col cols="3">
              <span class="subtitle-2">{{
                $t(sharedMessages.uploadUser)
              }}</span>
              <v-select
                :value="formFilterParams.uploadUsers"
                :items="filteredUserOptions"
                :label="userSelectLabel"
                item-text="title"
                multiple
                hide-details
                :no-data-text="$t(m.noUserFound)"
                @input="handleChangeInput('uploadUsers', $event)"
              >
                <template #prepend-item>
                  <v-text-field
                    v-model="searchUserKeyword"
                    prepend-inner-icon="mdi-magnify"
                    outlined
                    hide-details
                    class="mr-2 ml-2"
                    dense
                  ></v-text-field>
                </template>
              </v-select>
            </v-col>
            <v-col cols="3">
              <span class="subtitle-2">{{ $t(sharedMessages.tag) }}</span>
              <v-select
                :value="formFilterParams.tagIds"
                :items="filteredTagOptions"
                :label="tagSelectLabel"
                item-text="title"
                multiple
                hide-details
                :no-data-text="$t(m.noTagFound)"
                @input="handleChangeInput('tagIds', $event)"
              >
                <template #prepend-item>
                  <v-text-field
                    v-model="searchTagKeyword"
                    prepend-inner-icon="mdi-magnify"
                    outlined
                    hide-details
                    class="mr-2 ml-2"
                    dense
                  ></v-text-field>
                </template>
              </v-select>
            </v-col>
            <v-col cols="3">
              <span class="subtitle-2">{{
                $t(sharedMessages.department)
              }}</span>
              <v-select
                :value="formFilterParams.departmentUuids"
                :items="filteredDepartmentOptions"
                :label="departmentSelectLabel"
                item-text="title"
                multiple
                :no-data-text="$t(m.noDepartmentFound)"
                @input="handleChangeInput('departmentUuids', $event)"
              >
                <template #prepend-item>
                  <v-text-field
                    v-model="searchDepartmentKeyword"
                    prepend-inner-icon="mdi-magnify"
                    outlined
                    hide-details
                    class="mr-2 ml-2"
                    dense
                  ></v-text-field>
                </template>
              </v-select>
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
                    {{ $t(sharedMessages.latestOnly) }}
                  </div>
                </template>
              </v-checkbox>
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
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import {
  UseSdsFilter,
  SdsesFilterParamsKeys,
  SdsesFilterParamsValue,
} from '@/composables/useSdsFilter';
import { computed, ref, UnwrapRef } from 'vue';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);
const locale = i18n.locale;

const m = defineMessages({
  noUserFound: 'ユーザーが見つかりませんでした。',
  noTagFound: 'タグが見つかりませんでした。',
  noDepartmentFound: '部署が見つかりませんでした。',
});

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
const searchUserKeyword = ref<string>('');
const searchTagKeyword = ref<string>('');
const searchDepartmentKeyword = ref<string>('');

const userSelectLabel = computed(() =>
  props.formFilterParams.uploadUsers.length === 0
    ? $t(sharedMessages.selectPlease)
    : ''
);
const departmentSelectLabel = computed(() =>
  props.formFilterParams.departmentUuids.length === 0
    ? $t(sharedMessages.selectPlease)
    : ''
);
const tagSelectLabel = computed(() =>
  props.formFilterParams.tagIds.length === 0
    ? $t(sharedMessages.selectPlease)
    : ''
);
const statusSelectLabel = computed(() =>
  props.formFilterParams.statusGroupId.length === 0
    ? $t(sharedMessages.selectPlease)
    : ''
);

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

const filteredUserOptions = computed(() =>
  props.userOptions.filter((user) =>
    user.title.includes(searchUserKeyword.value.toLowerCase())
  )
);

const filteredTagOptions = computed(() =>
  props.tagOptions.filter((user) =>
    user.title.includes(searchTagKeyword.value.toLowerCase())
  )
);

const filteredDepartmentOptions = computed(() =>
  props.departmentOptions.filter((user) =>
    user.title.includes(searchDepartmentKeyword.value.toLowerCase())
  )
);
</script>

<style scoped lang="scss">
::v-deep .v-chip.before {
  background: #616161 !important;
}
::v-deep .v-chip.analyzing {
  background: #1976d2 !important;
}
::v-deep .v-chip.complete {
  background: #4caf50 !important;
}
::v-deep .v-chip.impossible {
  background: #ff5252 !important;
}
::v-deep .v-chip.check {
  background: #fb8c00 !important;
}
.export-btn {
  font-weight: 700;
}
</style>
