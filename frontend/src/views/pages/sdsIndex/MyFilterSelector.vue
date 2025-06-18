<template>
  <div>
    <template v-if="isFeatureActive(COMPANY_FEATURES.MANAGE_SEARCH_CRITERIA)">
      <v-tooltip
        v-model="showMyFilterTooltip"
        bottom
        content-class="my-filter-tooltip"
      >
        <template #activator="{}">
          <v-btn
            outlined
            class="ml-5 custom-form-item primary--text my-filter-button"
            :class="{ active: !!activeMyFilter }"
            @click.stop="showMyFilterTooltip = !showMyFilterTooltip"
          >
            <MyFilterIcon class="mr-2" :size="21" />
            {{
              activeMyFilter ? activeMyFilter.name : $t(sharedMessages.myFilter)
            }}
          </v-btn>
        </template>
        <div ref="tooltipRef">
          <div v-if="userSearchCriteriaList.length > 0">
            <div
              v-for="criteria in userSearchCriteriaList"
              :key="criteria.uuid"
              class="d-flex align-center criteria-item"
            >
              <template v-if="activeEditCriteria === criteria.uuid">
                <v-form
                  :ref="(el) => (formRef = el)"
                  v-model="isValidForm"
                  class="flex-grow-1"
                >
                  <v-text-field
                    v-model="formName"
                    outlined
                    dense
                    hide-details="auto"
                    :rules="[required, noLineBreak, isValidLength(48)]"
                    class="flex-grow-1 criteria-name"
                  />
                </v-form>
                <div class="flex-grow-0 button-area">
                  <v-btn
                    depressed
                    color="primary"
                    class="mr-2"
                    :disabled="isLoading"
                    @click="handleSaveClick(criteria.uuid)"
                    >{{ $t(sharedMessages.save) }}</v-btn
                  >
                  <v-btn
                    icon
                    small
                    color="error"
                    :disabled="isLoading"
                    @click="handleDeleteClick(criteria.uuid)"
                  >
                    <v-icon>mdi-delete</v-icon>
                  </v-btn>
                </div>
              </template>
              <template v-else>
                <div class="flex criteria-name">
                  <v-btn
                    v-if="!isActiveMyFilter(criteria.uuid)"
                    text
                    :ripple="false"
                    class="apply-filter-button"
                    @click="handleNameClick(criteria)"
                    >{{ criteria.name }}</v-btn
                  >
                  <span v-else class="active">{{ criteria.name }}</span>
                </div>
                <div class="flex-grow-0">
                  <v-btn depressed @click="handleEditClick(criteria.uuid)">{{
                    $t(m.editName)
                  }}</v-btn>
                </div>
              </template>
            </div>
          </div>
          <div v-else>
            {{ $t(m.noMyFilter) }}
          </div>
        </div>
        <DeleteMyFilterDialog
          v-model="showDeleteDialog"
          :search-criteria-id="deleteSearchCriteriaId"
          @deleted="emits('deleted')"
        />
      </v-tooltip>
    </template>
    <div v-else>
      <v-tooltip bottom>
        <template #activator="tooltipActivator">
          <v-btn
            outlined
            class="ml-5 custom-form-item primary--text my-filter-button-disabled"
            :ripple="false"
            v-bind="{ ...tooltipActivator.attrs }"
            v-on="{ ...tooltipActivator.on }"
          >
            <MyFilterIcon class="mr-2" :size="21" />
            {{ $t(sharedMessages.myFilter) }}
          </v-btn>
        </template>
        <div class="text-pre-line">
          {{ generateInactiveMessage($t(sharedMessages.myFilter)) }}
        </div>
      </v-tooltip>
    </div>
  </div>
</template>
<script setup lang="ts">
import { UserSearchCriteria } from '@/interfaces/api/general/company';
import { defineMessages } from '@/lib/i18n';
import { isValidLength, noLineBreak, required } from '@/lib/rule';
import store from '@/store';
import { dispatchUpdateUserSearchCriteria } from '@/store/main/actionsMain';
import {
  readAssertedCompanyId,
  readAssertedUserProfile,
} from '@/store/main/getters';
import DeleteMyFilterDialog from '@/views/pages/sdsIndex/DeleteMyFilterDialog.vue';
import { onBeforeUnmount, ref, watchEffect } from 'vue';
import MyFilterIcon from '@/components/icons/MyFilterIcon.vue';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  noMyFilter: 'こちらに保存したフィルターが表示されます。',
  editName: '名称編集',
});

const props = defineProps<{
  userSearchCriteriaList: UserSearchCriteria[];
  activeMyFilter: UserSearchCriteria | undefined;
}>();
const emits = defineEmits<{
  (e: 'updated', criteria: UserSearchCriteria): void;
  (e: 'deleted'): void;
  (e: 'applyMyFilter', criteria: UserSearchCriteria): void;
}>();

const activeEditCriteria = ref<string>();
const formRef = ref();
const isValidForm = ref(false);
const formName = ref('');
const tooltipRef = ref<HTMLElement>();
const isLoading = ref(false);
const showDeleteDialog = ref(false);
const deleteSearchCriteriaId = ref<string>('');

const { COMPANY_FEATURES, isFeatureActive, generateInactiveMessage } =
  useCompanyFeatureComposable();

const showMyFilterTooltip = ref(false);

const isActiveMyFilter = (uuid: string) => {
  return props.activeMyFilter?.uuid === uuid;
};

const handleNameClick = (criteria: UserSearchCriteria) => {
  showMyFilterTooltip.value = false;
  emits('applyMyFilter', criteria);
};

const handleEditClick = (uuid: string) => {
  const width = tooltipRef.value?.getBoundingClientRect().width;
  activeEditCriteria.value = uuid;
  formName.value =
    props.userSearchCriteriaList.find((criteria) => criteria.uuid === uuid)
      ?.name ?? '';
  // form に切り替わったときにもとの幅を維持する
  if (tooltipRef.value) {
    tooltipRef.value.style.width = `${width}px`;
  }
};

const handleSaveClick = async (uuid: string) => {
  formRef.value?.validate();
  if (!isValidForm.value) {
    return;
  }
  const criteria = props.userSearchCriteriaList.find(
    (criteria) => criteria.uuid === uuid
  );
  if (!criteria) {
    throw new Error('Criteria not found');
  }

  try {
    isLoading.value = true;
    const response = await dispatchUpdateUserSearchCriteria(store, {
      userId: readAssertedUserProfile(store).uuid,
      companyId: readAssertedCompanyId(store),
      searchCriteriaId: uuid,
      name: formName.value,
    });
    activeEditCriteria.value = undefined;
    if (!response?.data) {
      throw new Error('Failed to update user search criteria');
    }
    emits('updated', response.data);
  } finally {
    isLoading.value = false;
  }
};

const handleDeleteClick = async (uuid: string) => {
  const criteria = props.userSearchCriteriaList.find(
    (criteria) => criteria.uuid === uuid
  );
  if (!criteria) {
    throw new Error('Criteria not found');
  }

  showDeleteDialog.value = true;
  deleteSearchCriteriaId.value = uuid;
};

const clickEventListener = (e: MouseEvent) => {
  const target = e.target as HTMLElement;
  if (!showMyFilterTooltip.value || !tooltipRef.value) {
    return;
  }
  if (!tooltipRef.value.contains(target)) {
    showMyFilterTooltip.value = false;
    tooltipRef.value.style.width = 'auto';
  }
};

const reset = () => {
  activeEditCriteria.value = undefined;
  formName.value = '';
};

watchEffect(() => {
  if (showMyFilterTooltip.value) {
    document.addEventListener('click', clickEventListener);
  } else {
    document.removeEventListener('click', clickEventListener);
    reset();
  }
});

onBeforeUnmount(() => {
  document.removeEventListener('click', clickEventListener);
});
</script>
<style scoped lang="scss">
.criteria-item {
  min-width: 400px;
  padding: 4px 0;
  &:has(.v-text-field__details) {
    align-items: start !important;
    .button-area {
      margin-top: 2px;
    }
  }
}
.criteria-name {
  margin-right: 10px;
  button {
    text-transform: none !important;
    &:hover {
      color: #0f8277;
      font-weight: bold;
      opacity: 1;
    }
  }
  span {
    &.active {
      color: #0f8277;
      font-weight: bold;
      cursor: default;
    }
  }
}
.v-btn.custom-form-item {
  &.my-filter-button {
    border-color: #0f8277 !important;
    background-color: #eee !important;
    &.active {
      text-transform: none !important;
      background-color: #0f8277 !important;
      color: #fff !important;
    }
  }
  &.my-filter-button-disabled {
    cursor: default;
    opacity: 0.5;
    border-color: #0f8277 !important;
    background-color: #eee !important;
  }
}
.v-tooltip__content {
  &.my-filter-tooltip {
    pointer-events: auto;
    padding: 0;
    background-color: #fff !important;
    color: rgba(0, 0, 0, 0.6) !important;
    border-radius: 10px;
    opacity: 1;
    box-shadow: 0 2px 4px -1px rgba(0, 0, 0, 0.2),
      0 4px 5px 0 rgba(0, 0, 0, 0.14), 0 1px 10px 0 rgba(0, 0, 0, 0.12);
    max-height: 300px;
    overflow-y: auto;
    > div {
      padding: 20px 30px;
    }
  }
}

.apply-filter-button {
  background-color: #fff !important;
  padding: 0 !important;
  width: 100%;
  font-weight: normal;
  &::before {
    background-color: transparent !important;
  }
  :hover {
    background-color: transparent !important;
    ::before {
      opacity: 0 !important;
    }
  }
  :deep(.v-btn__content) {
    justify-content: start !important;
  }
}
</style>
