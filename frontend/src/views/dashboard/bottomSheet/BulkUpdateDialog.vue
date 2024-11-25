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
            <v-tab>{{ $t(m.add) }}</v-tab>
            <v-tab active-class="delete-active">{{
              $t(sharedMessages.delete)
            }}</v-tab>
          </v-tabs>
          <v-tabs-items v-model="activeTab">
            <v-tab-item>
              <v-card flat>
                <div v-if="currentStep === 'select'" class="my-4">
                  <p class="mb-0">
                    {{ $t(m.addInstructions1) }}
                  </p>
                  <p class="mb-0">
                    {{ $t(m.addInstructions2) }}
                  </p>
                  <p class="mb-4">{{ $t(sharedMessages.departmentInfo) }}</p>
                  <v-row>
                    <v-col cols="12">
                      <p class="font-weight-bold mb-2">
                        {{ $t(sharedMessages.department) }}
                      </p>
                      <v-autocomplete
                        v-model="selectedDepartments"
                        :rules="[]"
                        :items="companyDepartments"
                        background-color="#eee"
                        hide-data
                        item-text="name"
                        item-value="uuid"
                        :item-disabled="handleDepartmentItemDisabled"
                        outlined
                        dense
                        :label="$t(sharedMessages.department)"
                        multiple
                        :placeholder="$t(m.enterDepartment)"
                        prepend-inner-icon="mdi-account-multiple-outline"
                        return-object
                      />
                      <div class="chip-area">
                        <v-chip
                          v-for="department in selectedDepartments"
                          :key="department.uuid"
                          class="ma-1"
                          small
                          label
                          close
                          @click:close="removeDepartment(department.uuid)"
                        >
                          {{ department.name }}
                        </v-chip>
                      </div>
                    </v-col>
                  </v-row>

                  <v-row>
                    <v-col cols="12">
                      <p class="font-weight-bold mb-2">
                        {{ $t(sharedMessages.tag) }}
                      </p>
                      <v-autocomplete
                        v-model="selectedTags"
                        :rules="[]"
                        :items="tags"
                        background-color="#eee"
                        hide-data
                        deletable-chips
                        hide-selected
                        item-text="name"
                        item-value="id"
                        outlined
                        dense
                        :label="$t(sharedMessages.tag)"
                        multiple
                        :placeholder="$t(m.enterTag)"
                        prepend-inner-icon="mdi-tag-outline"
                        return-object
                        clearable
                      />
                      <div class="chip-area">
                        <v-chip
                          v-for="tag in selectedTags"
                          :key="tag.id"
                          class="ma-1"
                          small
                          label
                          close
                          @click:close="removeTag(tag.id)"
                        >
                          {{ tag.name }}
                        </v-chip>
                      </div>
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
                      <p class="mb-0">
                        {{ selectedTags.map((t) => t.name).join('、') }}
                      </p>
                    </v-col>
                  </v-row>
                </div>
              </v-card>
            </v-tab-item>
            <v-tab-item>
              <v-card flat>
                <div v-if="currentStep === 'select'" class="my-4">
                  <p class="mb-0">
                    {{ $t(sharedMessages.deleteInstructions1) }}
                  </p>
                  <p class="mb-0">
                    {{ $t(sharedMessages.deleteInstructions2) }}
                  </p>
                  <p class="mb-4">{{ $t(sharedMessages.departmentInfo) }}</p>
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
                      $t(sharedMessages.deleteConfirmation, {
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
                      <p class="mb-0">
                        {{ selectedTags.map((t) => t.name).join('、') }}
                      </p>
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
              :disabled="!isSelected"
              :color="isDeleteMode ? 'error' : 'primary'"
              text
              @click="handleNextStepClick"
              >{{ isDeleteMode ? $t(sharedMessages.delete) : $t(m.add)
              }}{{ $t(m.action) }}</v-btn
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
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  add: '追加',
  enterDepartment: '部署を入力...',
  enterTag: 'タグを入力...',
  addInstructions1:
    '追加したい項目を入力し、「追加する」ボタンを押してください。',
  addInstructions2: '追加できるのは自分が所属している部署のみです。',
  addConfirmation:
    '「実行する」をクリックすると、選択された{count}件のSDSファイルに以下の項目が追加されます。',
  deleteInstructions1:
    '削除したい項目を選択し、「削除する」ボタンを押してください。',
  deleteInstructions2: '削除できるのは自分が所属している部署のみです。',
  deleteConfirmation:
    '「実行する」をクリックすると、選択された{count}件のSDSファイルから以下の項目が削除されます。この操作は取り消すことはできません。',
  noDeletableDepartment: '削除可能な部署がありません。',
  noDeletableTag: '削除可能なタグがありません。',
  action: 'する',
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
const removeDepartment = (uuid: string) => {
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
    isDeleteMode.value ? sharedMessages.deleteConfirmation : m.addConfirmation
  );
});

const handleDepartmentItemDisabled = (item: Department) => {
  return (
    !isOwnDepartment(item.uuid) && !hasPermission(P.SDS_EDIT_OTHER_DEPARTMENT)
  );
};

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
</style>
