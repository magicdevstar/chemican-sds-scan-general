<template>
  <div class="py-2">
    <div class="d-flex flex-column justify-content-start">
      <span class="mr-2 mb-1 body-2"
        >{{ $t(sharedMessages.currentSearchCriteria) }} :</span
      >
      <div class="d-flex align-center justify-content-start">
        <div>
          <div
            v-if="
              currentFilterParams.sdsName ||
              currentFilterParams.productName ||
              currentFilterParams.manufacturerName ||
              currentFilterParams.productCode
            "
            class="d-flex align-center justify-content-start mb-1"
          >
            <v-chip
              v-if="currentFilterParams.sdsName"
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterParam('sdsName')"
            >
              {{ $t(sharedMessages.sdsName) }}:
              {{ currentFilterParams.sdsName }}
            </v-chip>
            <v-chip
              v-if="currentFilterParams.productName"
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterParam('productName')"
            >
              {{ $t(sharedMessages.productName) }}:
              {{ currentFilterParams.productName }}
            </v-chip>
            <v-chip
              v-if="currentFilterParams.manufacturerName"
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterParam('manufacturerName')"
            >
              {{ $t(sharedMessages.manufacturers) }}:
              {{ currentFilterParams.manufacturerName }}
            </v-chip>
            <v-chip
              v-if="currentFilterParams.productCode"
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterParam('productCode')"
            >
              {{ $t(sharedMessages.productCode) }}:
              {{ currentFilterParams.productCode }}
            </v-chip>
          </div>
          <div
            v-if="
              currentFilterParams.revisedAtStartDate ||
              currentFilterParams.revisedAtEndDate
            "
            class="d-flex align-center justify-content-start mb-1"
          >
            <span class="mr-2 mb-1 body-2"
              >{{ $t(sharedMessages.sdsRevisedAt) }} :</span
            >
            <v-chip
              v-if="currentFilterParams.revisedAtStartDate"
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterParam('revisedAtStartDate')"
            >
              {{ $t(sharedMessages.from) }}:
              {{ currentFilterParams.revisedAtStartDate }}
            </v-chip>
            <v-chip
              v-if="currentFilterParams.revisedAtEndDate"
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterParam('revisedAtEndDate')"
            >
              {{ $t(sharedMessages.until) }}:
              {{ currentFilterParams.revisedAtEndDate }}
            </v-chip>
          </div>
          <div
            v-if="
              currentFilterParams.createdAtStartDate ||
              currentFilterParams.createdAtEndDate
            "
            class="d-flex align-center justify-content-start mb-1"
          >
            <span class="mr-2 mb-1 body-2"
              >{{ $t(sharedMessages.pdfUploadDate) }} :</span
            >
            <v-chip
              v-if="currentFilterParams.createdAtStartDate"
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterParam('createdAtStartDate')"
            >
              {{ $t(sharedMessages.from) }}:
              {{ currentFilterParams.createdAtStartDate }}
            </v-chip>
            <v-chip
              v-if="currentFilterParams.createdAtEndDate"
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterParam('createdAtEndDate')"
            >
              {{ $t(sharedMessages.until) }}:
              {{ currentFilterParams.createdAtEndDate }}
            </v-chip>
          </div>
          <div
            v-if="currentFilterParams.statusGroupId.length"
            class="d-flex align-center justify-content-start mb-1"
          >
            <span class="body-2">{{ $t(sharedMessages.status) }} : </span
            >&nbsp;&nbsp;
            <StateChip
              v-for="statusId in currentFilterParams.statusGroupId"
              :key="statusId"
              :value="
                props.status.find((state) => state.value === statusId)?.value ||
                statusId
              "
              :class="`${statusChipClass(statusId)} mr-2`"
              @closeEvent="
                handleDeleteFilterFromArrayParam('statusGroupId', statusId)
              "
            />
          </div>
          <div
            v-if="currentFilterParams.uploadUsers.length"
            class="d-flex align-center justify-content-start mb-1"
          >
            <span class="body-2">{{ $t(sharedMessages.uploadUser) }} : </span
            >&nbsp;&nbsp;
            <v-chip
              v-for="(userId, index) in currentFilterParams.uploadUsers"
              :key="`user-${index}`"
              close
              small
              class="mr-2"
              @click:close="
                handleDeleteFilterFromArrayParam('uploadUsers', userId)
              "
            >
              {{ getUserName(userId) }}
            </v-chip>
          </div>
          <div
            v-if="
              currentFilterParams.tagIds.length &&
              props.tags.some((tag) =>
                currentFilterParams.tagIds.includes(tag.id)
              )
            "
            class="d-flex align-center justify-content-start mb-1"
          >
            <span class="body-2">{{ $t(sharedMessages.tag) }} : </span
            >&nbsp;&nbsp;
            <TagChip
              v-for="tagId in currentFilterParams.tagIds"
              :key="tagId"
              :tag="tags.find((tag) => tag.id === tagId) || props.tags[0]"
              add-class="mr-2"
              @closeEvent="handleDeleteFilterFromArrayParam('tagIds', tagId)"
            />
          </div>
          <div
            v-if="currentFilterParams.departmentUuids.length"
            class="d-flex align-center justify-content-start mb-1"
          >
            <span class="body-2">{{ $t(sharedMessages.department) }} : </span
            >&nbsp;&nbsp;
            <v-chip
              v-for="departmentUuid in currentFilterParams.departmentUuids"
              :key="departmentUuid"
              close
              small
              class="mr-2"
              @click:close="
                handleDeleteFilterFromArrayParam(
                  'departmentUuids',
                  departmentUuid
                )
              "
            >
              {{ getDepartmentName(departmentUuid) }}
            </v-chip>
          </div>
          <div
            v-if="currentFilterParams.dynamicListIds.length"
            class="d-flex align-center justify-content-start mb-1"
          >
            <span class="body-2">{{ $t(sharedMessages.checklist) }} : </span
            >&nbsp;&nbsp;
            <v-chip
              v-for="dynamicListId in currentFilterParams.dynamicListIds"
              :key="dynamicListId"
              close
              small
              class="mr-2"
              @click:close="
                handleDeleteFilterFromArrayParam(
                  'dynamicListIds',
                  dynamicListId
                )
              "
            >
              {{ getDynamicListName(dynamicListId) }}
            </v-chip>
          </div>
          <div
            v-if="currentFilterParams.isLatestOnly"
            class="d-flex align-center justify-content-start mb-1"
          >
            <v-chip
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterParam('isLatestOnly')"
            >
              {{ $t(sharedMessages.latestOnly) }}
            </v-chip>
          </div>
        </div>

        <v-spacer></v-spacer>

        <v-btn text class="text-decoration-underline" @click="resetFilters">
          {{ $t(sharedMessages.clearFilters) }}
        </v-btn>
      </div>
    </div>
  </div>
</template>

<script lang="ts" setup>
import StateChip from '@/components/StateChip.vue';
import TagChip from '@/components/TagChip.vue';
import {
  SdsesFilterParams,
  SdsesFilterParamsKeys,
  SdsesFilterParamsValue,
  UseSdsFilter,
} from '@/composables/useSdsFilter';
import { DynamicList } from '@/interfaces/api/general/dynamicList';
import { Department } from '@/interfaces/model/general/department';
import { Tag } from '@/interfaces/model/general/tag';
import { User } from '@/interfaces/vuex/user';
import sharedMessages from '@/lib/shared-messages';
import { UnwrapRef } from 'vue';

const props = defineProps<{
  uploadUsers: User[];
  tags: Tag[];
  status: UnwrapRef<UseSdsFilter['statusOptions']>;
  departments: Department[];
  dynamicLists: DynamicList[];
  currentFilterParams: SdsesFilterParams;
  resetFilters;
}>();

const emits = defineEmits<{
  (
    e: 'update',
    key: SdsesFilterParamsKeys,
    value: SdsesFilterParamsValue
  ): void;
}>();

const handleDeleteFilterFromArrayParam = (
  key: SdsesFilterParamsKeys,
  value: string | number
) => {
  const array = props.currentFilterParams[key];
  if (!Array.isArray(array)) {
    throw new Error(`value is not array. key:${key}`);
  }

  emits(
    'update',
    key,
    array.filter((v) => v !== value)
  );
};

const handleDeleteFilterParam = (key: SdsesFilterParamsKeys) => {
  emits('update', key, undefined);
};

const getUserName = (userId: string): string => {
  const user = props.uploadUsers.find((user) => user.uuid === userId);

  if (!user) {
    return '';
  }

  return `${user.last_name || 'Unknown'} ${user.first_name || ''}`;
};

const statusChipClass = (stateValue: string): string => {
  const state = props.status.find((state) => state.value === stateValue);
  return state ? `${state.state} mr-2` : 'mr-2';
};

const getDepartmentName = (departmentUuid: string) =>
  props.departments.find((department) => department.uuid === departmentUuid)
    ?.name ?? '';

const getDynamicListName = (dynamicListId: number) =>
  props.dynamicLists.find((dynamicList) => dynamicList.id === dynamicListId)
    ?.name ?? '';
</script>
