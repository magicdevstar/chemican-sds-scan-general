<template>
  <v-dialog
    v-model="localValue"
    width="500"
    :retain-focus="false"
    :persistent="isLoading"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <BaseFormCard header="ユーザーを招待">
      <template #content>
        <v-card-text class="mt-2">
          <CompanyUserForm
            ref="formRef"
            :user-form="userForm"
            :selectable-departments="selectableDepartments"
            @update:userForm="updateUserForm($event)"
            @update:isValidForm="isValidForm = $event"
          />
        </v-card-text>
      </template>

      <template #action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn
            color="cancel"
            text
            :loading="isLoading"
            @click="handleCancelClick"
          >
            キャンセル
          </v-btn>
          <v-btn
            color="primary"
            text
            :loading="isLoading"
            @click="handleInviteClick"
          >
            作成する
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { reactive, ref, watch } from 'vue';
import { RoleId } from '@/lib/enum';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import CompanyUserForm from '@/views/components/views/company/CompanyUserForm.vue';
import {
  CompanyUserFormData,
  useUserComposable,
} from '@/views/composables/main/general/useUser';
import { Department } from '@/interfaces/model/general/department';

const { createCompanyUser } = useUserComposable();

const props = defineProps<{
  value: boolean;
  selectableDepartments: Department[];
}>();
const emits = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'invited'): void;
}>();

const localValue = ref(props.value);

watch(
  () => props.value,
  (newValue) => {
    localValue.value = newValue;
  }
);

const isValidForm = ref(false);
const isLoading = ref(false);
const formRef = ref();
const userForm = reactive<CompanyUserFormData>({
  firstName: '',
  lastName: '',
  middleName: '',
  email: '',
  departments: [],
  position: '',
  phone: '',
  roleId: RoleId.USER_VIEWER.value,
});

const resetForm = () => {
  userForm.firstName = '';
  userForm.lastName = '';
  userForm.middleName = '';
  userForm.email = '';
  userForm.departments = [];
  userForm.position = '';
  userForm.phone = '';
  userForm.roleId = RoleId.USER_VIEWER.value;
};

const closeDialog = () => {
  if (isLoading.value) {
    return;
  }
  resetForm();
  formRef.value.resetValidation();
  localValue.value = false;
  emits('input', false);
};

const handleInviteClick = async () => {
  formRef.value.validate();
  if (!isValidForm.value) {
    return;
  }
  isLoading.value = true;
  try {
    await createCompanyUser(userForm);
    isLoading.value = false;
    closeDialog();
    emits('invited');
  } catch (e) {
    isLoading.value = false;
  }
};

const handleCancelClick = () => {
  closeDialog();
};

const updateUserForm = (updatedForm: CompanyUserFormData) => {
  Object.assign(userForm, updatedForm);
};
</script>
<style scoped lang="scss"></style>
