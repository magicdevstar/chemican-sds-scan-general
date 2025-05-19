<template>
  <v-dialog
    v-model="dialogValue"
    width="500"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <BaseFormCard :header="dialogTitle">
      <template #content>
        <v-card-text class="mt-2">
          <v-tabs v-model="activeTab" @change="handleTabChange">
            <v-tab>{{ $t(sharedMessages.add) }}</v-tab>
            <v-tab active-class="delete-active">{{
              $t(sharedMessages.delete)
            }}</v-tab>
          </v-tabs>
          <v-tabs-items v-model="activeTab">
            <v-tab-item>
              <v-card flat>
                <div v-if="currentStep === 'select'" class="my-4">
                  <p class="mb-0 preline">
                    {{ $t(m.addInstructions) }}
                  </p>
                  <p class="mb-4">
                    <i18n :path="sharedMessages.departmentInfo"
                      ><template #br><br /></template
                    ></i18n>
                  </p>
                  <v-row>
                    <v-col cols="12">
                      <DepartmentSelectInTextField
                        class="mb-4"
                        disable-chip-handler
                        :label="$t(sharedMessages.department)"
                        :placeholder="$t(sharedMessages.selectPlease)"
                        :text-field-placeholder="
                          $t(sharedMessages.searchDepartment)
                        "
                        :options="
                          convertAnyListToSelectList(
                            companyDepartments,
                            'uuid',
                            'name'
                          )
                        "
                        :selected-values="
                          selectedDepartments.map((d) => d.uuid)
                        "
                        @onChange="updateSelectDepartments($event)"
                      />
                    </v-col>
                  </v-row>

                  <v-row>
                    <v-col cols="12">
                      <SelectTags
                        :disabled="!hasEditPermission"
                        @updateTags="updateSelectTags($event)"
                      />
                    </v-col>
                  </v-row>
                </div>
                <div v-else class="my-4">
                  <p class="mb-4">
                    {{ $t(m.addConfirmation, { count: selectedSdsCount }) }}
                  </p>
                  <v-row>
                    <v-col cols="12">
                      <p class="font-weight-bold mb-2">
                        {{ $t(sharedMessages.department) }}
                      </p>
                      <p class="mb-0">
                        {{ selectedDepartments.map((d) => d.name).join('、') }}
                      </p>
                    </v-col>
                    <v-col cols="12">
                      <p class="font-weight-bold mb-2">
                        {{ $t(sharedMessages.tag) }}
                      </p>
                      <TagChip
                        v-for="tag in selectedTags"
                        :key="tag.id"
                        :tag="tags.find((t) => t.id === tag.id) || tags[0]"
                        class="mr-2"
                        is-label
                      />
                    </v-col>
                  </v-row>
                </div>
              </v-card>
            </v-tab-item>
            <v-tab-item>
              <v-card flat>
                <div v-if="currentStep === 'select'" class="my-4">
                  <p class="mb-0 preline">
                    {{ $t(m.deleteInstructions) }}
                  </p>
                  <p class="mb-4">
                    <i18n :path="sharedMessages.departmentInfo"
                      ><template #br><br /></template
                    ></i18n>
                  </p>
                  <v-row>
                    <v-col cols="12">
                      <p class="font-weight-bold mb-2">
                        {{ $t(sharedMessages.department) }}
                      </p>
                      <div class="chip-area">
                        <v-chip
                          v-for="department in existingDepartments"
                          :key="department.uuid"
                          class="ma-1"
                          :class="{
                            selected: isSelectedDepartment(department.uuid),
                          }"
                          small
                          label
                          :disabled="handleDepartmentItemDisabled(department)"
                          @click="toggleDepartment(department)"
                        >
                          {{ department.name }}
                        </v-chip>
                        <span v-if="existingDepartments.length === 0">{{
                          $t(m.noDeletableDepartment)
                        }}</span>
                      </div>
                    </v-col>
                    <v-col cols="12">
                      <p class="font-weight-bold mb-2">
                        {{ $t(sharedMessages.tag) }}
                      </p>
                      <div class="chip-area">
                        <v-chip
                          v-for="tag in existingTags"
                          :key="tag.id"
                          class="ma-1"
                          :class="{ selected: isSelectedTag(tag.id) }"
                          small
                          label
                          @click="toggleTag(tag)"
                        >
                          {{ tag.name }}
                        </v-chip>
                        <span v-if="existingTags.length === 0">{{
                          $t(m.noDeletableTag)
                        }}</span>
                      </div>
                    </v-col>
                  </v-row>
                </div>
                <div v-else class="my-4">
                  <p class="mb-4">
                    {{
                      $t(m.deleteConfirmation, {
                        count: selectedSdsCount,
                      })
                    }}
                  </p>
                  <v-row>
                    <v-col cols="12">
                      <p class="font-weight-bold mb-2">
                        {{ $t(sharedMessages.department) }}
                      </p>
                      <p class="mb-0">
                        {{ selectedDepartments.map((d) => d.name).join('、') }}
                      </p>
                    </v-col>
                    <v-col cols="12">
                      <p class="font-weight-bold mb-2">
                        {{ $t(sharedMessages.tag) }}
                      </p>
                      <TagChip
                        v-for="tag in selectedTags"
                        :key="tag.id"
                        :tag="tags.find((t) => t.id === tag.id) || tags[0]"
                        class="mr-2"
                        is-label
                      />
                    </v-col>
                  </v-row>
                </div>
              </v-card>
            </v-tab-item>
          </v-tabs-items>
        </v-card-text>
      </template>

      <template #action>
        <v-card-actions>
          <v-btn
            v-if="currentStep === 'confirm'"
            color="cancel"
            text
            @click="handleBackStepClick"
          >
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="handleCancelClick">
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <template v-if="currentStep === 'select'">
            <v-btn
              :disabled="isNextButtonDisabled"
              :color="isDeleteMode ? 'error' : 'primary'"
              text
              @click="handleNextStepClick"
              >{{
                isDeleteMode
                  ? $t(sharedMessages.deleteAction)
                  : $t(sharedMessages.addAction)
              }}</v-btn
            >
          </template>
          <template v-else>
            <v-btn
              :color="isDeleteMode ? 'error' : 'primary'"
              text
              @click="handleExecuteClick"
              >{{ $t(sharedMessages.execute) }}</v-btn
            >
          </template>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>

<script setup lang="ts">
import { computed, onBeforeMount, ref, watch } from 'vue';
import { UpdateCompanySdsesRequestBody } from '@/interfaces/api/general/company';
import { Department } from '@/interfaces/model/general/department';
import { Sds } from '@/interfaces/model/general/sds';
import { TagResponse } from '@/interfaces/model/general/tag';
import { useDepartmentComposable } from '@/composables/useDepartment';
import { useTagComposable } from '@/composables/useTag';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import DepartmentSelectInTextField from '@/components/DepartmentSelectInTextField.vue';
import SelectTags from '@/components/SelectTags.vue';
import TagChip from '@/components/TagChip.vue';
import { convertAnyListToSelectList } from '@/lib/formItem';
import { defineMessages } from '@/lib/i18n';
import { i18n as i18nModule } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import { readUserProfile } from '@/store/main/getters';
import { store } from '@/store/index';
import { commitAddNotification } from '@/store/main/mutations';

const $t = i18nModule.t.bind(i18nModule);

const m = defineMessages({
  addConfirmationTitle: '選択した項目を一括追加しますか？',
  addInstructions:
    '追加したい項目を入力し、「追加する」ボタンを押してください。',
  addConfirmation:
    '「実行する」をクリックすると、選択された{count}件のSDSファイルに以下の項目が追加されます。',
  deleteInstructions:
    '削除したい項目を選択し、「削除する」ボタンを押してください。',
  deleteConfirmationTitle: '選択した項目を一括削除しますか？',
  deleteConfirmation:
    '「実行する」をクリックすると、選択された{count}件のSDSファイルから以下の項目が削除されます。この操作は取り消すことはできません。',
  noDeletableDepartment: '削除可能な部署がありません。',
  noDeletableTag: '削除可能なタグがありません。',
});

const { getCompanyDepartments } = useDepartmentComposable();
const { tags, getCompanyTag } = useTagComposable();

const props = defineProps<{
  value: boolean;
  selectedSdses: Sds[];
  selectedSdsCount: number;
}>();
const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (
    e: 'update',
    form: Omit<UpdateCompanySdsesRequestBody, 'sds_uuid_list'>
  ): void;
}>();

const dialogValue = ref(props.value);

watch(
  () => props.value,
  (newValue) => {
    dialogValue.value = newValue;
  }
);

watch(dialogValue, (newValue) => {
  emit('input', newValue);
});

const { companyDepartments, isOwnDepartment } = useDepartmentComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const selectedDepartments = ref<Department[]>([]);
const selectedTags = ref<TagResponse[]>([]);

const activeTab = ref<number>();
const isDeleteMode = computed(() => {
  return activeTab.value === 1;
});
const currentStep = ref<'select' | 'confirm'>('select');

const isSelected = computed(() => {
  return selectedDepartments.value.length > 0 || selectedTags.value.length > 0;
});

const existingDepartments = computed(() => {
  const hashMap = new Map<string, Department>();
  props.selectedSdses.forEach((sds) => {
    sds.departments.forEach((d) => {
      if (!companyDepartments.value.find((cd) => cd.uuid === d.uuid)) {
        return;
      }
      hashMap.set(d.uuid, d);
    });
  });
  return Array.from(hashMap.values());
});
const existingTags = computed(() => {
  const hashMap = new Map<number, TagResponse>();
  props.selectedSdses.forEach((sds) => {
    sds.tags.forEach((t) => {
      hashMap.set(t.id, t);
    });
  });
  return Array.from(hashMap.values());
});

const updateSelectDepartments = (updateValues: string[]) => {
  if (!hasPermission(P.SDS_EDIT_OTHER_DEPARTMENT)) {
    const userDepartmentIds = readUserProfile(store).departments.map(
      (d) => d.uuid
    );

    const hasNonUserDepartment = updateValues.some(
      (id) => !userDepartmentIds.includes(id)
    );

    if (hasNonUserDepartment) {
      commitAddNotification(store, {
        messageKey: '管理者以外は、他部署のSDSを編集することはできません。',
        color: 'error',
      });
      return;
    }
  }

  const formattedSelectDepartment = updateValues
    .map((d) => companyDepartments.value.find((cd) => cd.uuid === d))
    .filter((d) => !!d);
  selectedDepartments.value = formattedSelectDepartment;
};
const updateSelectTags = (updateValues: number[]) => {
  const formattedSelectTags = updateValues
    .map((t) => tags.value.find((tag) => tag.id === t))
    .filter((t) => !!t);
  selectedTags.value = formattedSelectTags;
};

const closeDialog = () => {
  activeTab.value = 0;
  selectedDepartments.value = [];
  selectedTags.value = [];
  currentStep.value = 'select';
  dialogValue.value = false;
};

const handleTabChange = () => {
  selectedDepartments.value = [];
  selectedTags.value = [];
  currentStep.value = 'select';
};
const handleNextStepClick = () => {
  currentStep.value = 'confirm';
};
const handleBackStepClick = () => {
  currentStep.value = 'select';
};
const handleExecuteClick = () => {
  if (!hasEditPermission.value) {
    commitAddNotification(store, {
      messageKey: '管理者以外は、他部署のSDSを編集することはできません。',
      color: 'error',
    });
    return;
  }

  if (isDeleteMode.value) {
    emit('update', {
      delete_department_id_list: selectedDepartments.value.map((d) => d.uuid),
      delete_tag_id_list: selectedTags.value.map((t) => t.id),
    });
  } else {
    emit('update', {
      add_department_id_list: selectedDepartments.value.map((d) => d.uuid),
      add_tag_id_list: selectedTags.value.map((t) => t.id),
    });
  }
  closeDialog();
};
const handleCancelClick = () => {
  closeDialog();
};

const toggleDepartment = (department: Department) => {
  if (selectedDepartments.value.find((d) => d.uuid === department.uuid)) {
    removeDepartment(department.uuid);
  } else {
    selectedDepartments.value.push(department);
  }
};
const removeDepartment = (uuid?: string) => {
  if (!uuid) return;
  selectedDepartments.value = selectedDepartments.value.filter(
    (department: Department) => department.uuid !== uuid
  );
};
const toggleTag = (tag: TagResponse) => {
  if (selectedTags.value.find((t) => t.id === tag.id)) {
    removeTag(tag.id);
  } else {
    selectedTags.value.push(tag);
  }
};
const removeTag = (id: number) => {
  selectedTags.value = selectedTags.value.filter(
    (tag: TagResponse) => tag.id !== id
  );
};

const isSelectedDepartment = (uuid: string) => {
  return selectedDepartments.value.some((d) => d.uuid === uuid);
};
const isSelectedTag = (id: number) => {
  return selectedTags.value.some((t) => t.id === id);
};
const dialogTitle = computed(() => {
  if (currentStep.value === 'select') {
    return $t(sharedMessages.bulkEdit);
  }
  return $t(
    isDeleteMode.value ? m.deleteConfirmationTitle : m.addConfirmationTitle
  );
});

const handleDepartmentItemDisabled = (item: Department) => {
  return (
    !isOwnDepartment(item.uuid) && !hasPermission(P.SDS_EDIT_OTHER_DEPARTMENT)
  );
};

const hasEditPermission = computed(() => {
  if (hasPermission(P.SDS_EDIT_OTHER_DEPARTMENT)) {
    return true;
  }

  if (!hasPermission(P.SDS_EDIT_OWN_DEPARTMENT)) {
    return false;
  }

  const userDepartmentIds = readUserProfile(store).departments.map(
    (d) => d.uuid
  );

  for (const sds of props.selectedSdses) {
    if (!sds.departments || sds.departments.length === 0) {
      continue;
    }

    const sdsDepartmentIds = sds.departments.map((d) => d.uuid);

    if (!sdsDepartmentIds.some((id) => userDepartmentIds.includes(id))) {
      return false;
    }
  }

  return true;
});

const isNextButtonDisabled = computed(() => {
  return !isSelected.value || !hasEditPermission.value;
});

onBeforeMount(async () => {
  await getCompanyDepartments();
  await getCompanyTag();
});
</script>

<style scoped lang="scss">
::v-deep(.v-slide-group__wrapper):has(.delete-active) .v-tabs-slider {
  background-color: #ff5252;
}
.delete-active {
  color: #ff5252;
}
.v-chip.selected {
  border: 1px solid #ff5252;
}
.v-chip:not(.selected) {
  border: 1px solid #e0e0e0;
}
.chip-area {
  overflow-x: auto;
}
::v-deep(.v-chip) {
  max-width: none;
}
.v-select-list ::v-deep(.v-list-item--disabled) {
  .v-icon,
  .v-list-item__title {
    color: #757575 !important;
  }
  opacity: 0.3 !important;
}
.preline {
  white-space: pre-line;
}
</style>
