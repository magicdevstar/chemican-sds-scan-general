<template>
  <div class="py-2">
    <div class="d-flex flex-column justify-content-start">
      <span class="mr-2 mb-1 body-2"
        >{{ $t(sharedMessages.currentSearchCriteria) }} :</span
      >
      <div class="d-flex align-center justify-content-start">
        <div class="d-flex flex-column item-gap">
          <div
            v-if="
              currentFilterParams.sdsName ||
              currentFilterParams.productName ||
              currentFilterParams.manufacturerName ||
              currentFilterParams.productCode
            "
            class="d-flex align-center justify-content-start"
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
            class="d-flex align-center justify-content-start"
          >
            <span class="mr-2 mb-1 body-2"
              >{{ $t(sharedMessages.sdsRevisedAt) }} :</span
            >
            <div>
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
          </div>
          <div
            v-if="
              currentFilterParams.createdAtStartDate ||
              currentFilterParams.createdAtEndDate
            "
            class="d-flex align-center justify-content-start"
          >
            <span class="mr-2 mb-1 body-2"
              >{{ $t(sharedMessages.pdfUploadDate) }} :</span
            >
            <div>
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
          </div>
          <div
            v-if="currentFilterParams.statusGroupId.length"
            class="d-flex align-center justify-content-start"
          >
            <span class="body-2 flex-grow-0 flex-shrink-0 mr-2"
              >{{ $t(sharedMessages.status) }} :
            </span>
            <div>
              <StateChip
                v-for="statusId in currentFilterParams.statusGroupId"
                :key="statusId"
                :value="
                  props.status.find((state) => state.value === statusId)
                    ?.value || statusId
                "
                :class="`${statusChipClass(statusId)} mr-2`"
                @closeEvent="
                  handleDeleteFilterFromArrayParam('statusGroupId', statusId)
                "
              />
            </div>
          </div>
          <div
            v-if="currentFilterParams.assigneeUsers.length"
            class="d-flex align-center justify-content-start"
          >
            <span class="body-2 flex-grow-0 flex-shrink-0 mr-2"
              >{{ $t(sharedMessages.assignee) }} :
            </span>
            <div>
              <v-chip
                v-for="(userId, index) in currentFilterParams.assigneeUsers"
                :key="`user-${index}`"
                close
                small
                class="mr-2"
                @click:close="
                  handleDeleteFilterFromArrayParam('assigneeUsers', userId)
                "
              >
                {{ getUserName(userId) }}
              </v-chip>
            </div>
          </div>
          <div
            v-if="
              currentFilterParams.tagIds.length &&
              props.tags.some((tag) =>
                currentFilterParams.tagIds.includes(tag.id)
              )
            "
            class="d-flex align-center justify-content-start"
          >
            <span class="body-2 flex-grow-0 flex-shrink-0 mr-2"
              >{{ $t(sharedMessages.tag) }} :
            </span>
            <div>
              <TagChip
                v-for="tagId in currentFilterParams.tagIds"
                :key="tagId"
                :tag="tags.find((tag) => tag.id === tagId) || props.tags[0]"
                add-class="mr-2"
                @closeEvent="handleDeleteFilterFromArrayParam('tagIds', tagId)"
              />
            </div>
          </div>
          <div
            v-if="currentFilterParams.departmentUuids.length"
            class="d-flex align-center justify-content-start"
          >
            <span class="body-2 flex-grow-0 flex-shrink-0 mr-2"
              >{{ $t(sharedMessages.department) }} :
            </span>
            <div class="d-flex flex-wrap chip-gap">
              <TextTruncatedChip
                v-for="departmentUuid in currentFilterParams.departmentUuids"
                :key="departmentUuid"
                :text="getDepartmentName(departmentUuid)"
                @click:close="
                  handleDeleteFilterFromArrayParam(
                    'departmentUuids',
                    departmentUuid
                  )
                "
              />
            </div>
          </div>
          <div
            v-if="currentFilterParams.dynamicListIds.length"
            class="d-flex align-center justify-content-start"
          >
            <span class="body-2 flex-grow-0 flex-shrink-0 mr-2"
              >{{ $t(sharedMessages.checklist) }} :
            </span>
            <div class="d-flex flex-wrap chip-gap">
              <TextTruncatedChip
                v-for="dynamicListId in currentFilterParams.dynamicListIds"
                :key="dynamicListId"
                :text="getDynamicListName(dynamicListId)"
                @click:close="
                  handleDeleteFilterFromArrayParam(
                    'dynamicListIds',
                    dynamicListId
                  )
                "
              />
            </div>
          </div>
          <div
            v-if="currentFilterParams.isLatestOnly"
            class="d-flex align-center justify-content-start"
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
      </div>
      <div class="mt-2">
        <v-btn class="mr-2 clear-button" outlined @click="resetFilters">
          <v-icon>mdi-minus</v-icon>
          {{ $t(sharedMessages.clearFilters) }}
        </v-btn>
        <v-btn
          v-if="isFeatureActive(COMPANY_FEATURES.MANAGE_SEARCH_CRITERIA)"
          outlined
          color="primary"
          @click="showSaveMyFilterDialog = true"
        >
          <v-icon>mdi-plus</v-icon>
          {{ $t(m.saveToMyFilter) }}
        </v-btn>
        <v-tooltip v-else bottom>
          <template #activator="tooltipActivator">
            <v-btn
              outlined
              color="primary"
              class="button-disabled"
              :ripple="false"
              v-bind="{ ...tooltipActivator.attrs }"
              v-on="{ ...tooltipActivator.on }"
            >
              <v-icon>mdi-plus</v-icon>
              {{ $t(m.saveToMyFilter) }}
            </v-btn>
          </template>
          <div class="text-pre-line">
            {{ generateInactiveMessage($t(sharedMessages.myFilter)) }}
          </div>
        </v-tooltip>
        <SaveMyFilterDialog
          v-model="showSaveMyFilterDialog"
          @created="(value) => emits('created:myFilter', value)"
        />
      </div>
    </div>
  </div>
</template>

<script lang="ts" setup>
import StateChip from '@/components/StateChip.vue';
import TagChip from '@/components/TagChip.vue';
import TextTruncatedChip from '@/components/TextTruncatedChip.vue';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import {
  SdsesFilterParams,
  SdsesFilterParamsKeys,
  SdsesFilterParamsValue,
  UseSdsFilter,
} from '@/composables/useSdsFilter';
import { UserSearchCriteria } from '@/interfaces/api/general/company';
import { DynamicList } from '@/interfaces/api/general/dynamicList';
import { Department } from '@/interfaces/model/general/department';
import { Tag } from '@/interfaces/model/general/tag';
import { User } from '@/interfaces/vuex/user';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import SaveMyFilterDialog from '@/views/pages/sdsIndex/SaveMyFilterDialog.vue';
import { ref, UnwrapRef } from 'vue';

const props = defineProps<{
  companyUsers: User[];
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
  (e: 'created:myFilter', value: UserSearchCriteria): void;
}>();

const showSaveMyFilterDialog = ref(false);
const m = defineMessages({
  saveToMyFilter: 'マイフィルターに保存する',
});

const { isFeatureActive, COMPANY_FEATURES, generateInactiveMessage } =
  useCompanyFeatureComposable();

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
  const user = props.companyUsers.find((user) => user.uuid === userId);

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
<style scoped lang="scss">
.chip-gap {
  gap: 4px 8px;
}
.item-gap {
  gap: 4px;
}
.button-disabled {
  cursor: default;
  pointer-events: auto;
  color: rgba(0, 0, 0, 0.26) !important;
}
.clear-button {
  border-color: #bdbdbd;
  color: rgba(0, 0, 0, 0.6);
  i {
    color: rgba(0, 0, 0, 0.6) !important;
  }
}
</style>
