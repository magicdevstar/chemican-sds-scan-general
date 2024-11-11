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
              currentFilterParams.sdsName || currentFilterParams.productName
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
              {{ $t(sharedMessages.start) }}:
              {{ currentFilterParams.revisedAtStartDate }}
            </v-chip>
            <v-chip
              v-if="currentFilterParams.revisedAtEndDate"
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterParam('revisedAtEndDate')"
            >
              {{ $t(sharedMessages.end) }}:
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
              {{ $t(sharedMessages.start) }}:
              {{ currentFilterParams.createdAtStartDate }}
            </v-chip>
            <v-chip
              v-if="currentFilterParams.createdAtEndDate"
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterParam('createdAtEndDate')"
            >
              {{ $t(sharedMessages.end) }}:
              {{ currentFilterParams.createdAtEndDate }}
            </v-chip>
          </div>
          <div
            v-if="currentFilterParams.statusGroupId.length"
            class="d-flex align-center justify-content-start mb-1"
          >
            <span class="body-2">{{ $t(sharedMessages.status) }} : </span
            >&nbsp;&nbsp;
            <v-chip
              v-for="(statusId, index) in currentFilterParams.statusGroupId"
              :key="`status-${index}`"
              close
              small
              class="mr-2"
              @click:close="
                handleDeleteFilterFromArrayParam('statusGroupId', statusId)
              "
            >
              {{ statusId }}
            </v-chip>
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
            v-if="currentFilterParams.tagIds.length"
            class="d-flex align-center justify-content-start mb-1"
          >
            <span class="body-2">{{ $t(sharedMessages.tag) }} : </span
            >&nbsp;&nbsp;
            <v-chip
              v-for="tagId in currentFilterParams.tagIds"
              :key="tagId"
              close
              small
              class="mr-2"
              @click:close="handleDeleteFilterFromArrayParam('tagIds', tagId)"
            >
              {{ getTagName(tagId) }}
            </v-chip>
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
import {
  SdsesFilterParams,
  SdsesFilterParamsKeys,
  SdsesFilterParamsValue,
} from '@/composables/useSdsFilter';
import { Department } from '@/interfaces/model/general/department';
import { TagResponse } from '@/interfaces/model/general/tag';
import { User } from '@/interfaces/vuex/user';
import sharedMessages from '@/lib/shared-messages';

const props = defineProps<{
  uploadUsers: User[];
  tags: TagResponse[];
  departments: Department[];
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
  const array = props.currentFilterParams[key] as string[];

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

const getTagName = (tagId: number) =>
  props.tags.find((tag) => tag.id === tagId)?.name ?? '';

const getDepartmentName = (departmentUuid: string) =>
  props.departments.find((department) => department.uuid === departmentUuid)
    ?.name ?? '';
</script>
