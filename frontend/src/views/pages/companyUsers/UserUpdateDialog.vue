<template>
  <v-dialog
    v-model="localValue"
    width="500"
    :retain-focus="false"
    :persistent="isLoading"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <BaseFormCard :header="$t(m.userInformationChange)">
      <template #content>
        <v-card-text class="mt-2">
          <CompanyUserForm
            ref="formRef"
            :user-form="userForm"
            is-edit
            :is-me="isMe"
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
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-btn
            color="primary"
            text
            :loading="isLoading"
            @click="handleUpdateClick"
          >
            {{ $t(sharedMessages.update) }}
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>

<script setup lang="ts">
import { User } from '@/interfaces/vuex/user';
import store from '@/store';
import { readAssertedUserProfile } from '@/store/main/getters';
import { computed, reactive, ref, watch } from 'vue';
import { RoleId } from '@/lib/enum';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import CompanyUserForm from '@/views/pages/companyUsers/CompanyUserForm.vue';
import { CompanyUserFormData, useUserComposable } from '@/composables/useUser';
import { Department } from '@/interfaces/model/general/department';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  userInformationChange: 'ユーザー情報を変更',
});

const { updateUser } = useUserComposable();

const props = defineProps<{
  value: boolean;
  user?: User;
  selectableDepartments: Department[];
}>();
const emits = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'updated'): void;
}>();

const isMe = computed(() => {
  return readAssertedUserProfile(store).uuid === props.user?.uuid;
});
const localValue = ref(props.value);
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
  isSubscribe: true,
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
  userForm.isSubscribe = true;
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

const handleUpdateClick = async () => {
  formRef.value.validate();
  if (!isValidForm.value) {
    return;
  }
  try {
    isLoading.value = true;
    await updateUser(props.user?.uuid || '', {
      firstName: userForm.firstName,
      lastName: userForm.lastName,
      middleName: userForm.middleName,
      position: userForm.position,
      phone: userForm.phone,
      isSubscribe: userForm.isSubscribe,
      departments: userForm.departments,
      roleId: userForm.roleId,
    });
    isLoading.value = false;
    closeDialog();
    emits('updated');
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

watch(
  () => props.user,
  (newValue) => {
    if (!newValue) {
      resetForm();
      return;
    }
    userForm.firstName = newValue.first_name;
    userForm.lastName = newValue.last_name;
    userForm.middleName = newValue.middle_name;
    userForm.email = newValue.email;
    userForm.departments = newValue.departments;
    userForm.position = newValue.position;
    userForm.isSubscribe = newValue.is_subscribe;
    userForm.phone = newValue.phone;
    userForm.roleId = newValue.role_id;
  }
);

watch(
  () => props.value,
  (newValue) => {
    localValue.value = newValue;
  }
);
</script>

<style scoped lang="scss"></style>
