<template>
  <v-dialog v-model="value" width="500" :retain-focus="false" @click:outside="closeDialog" :persistent="isLoading">
    <BaseFormCard header="ユーザーを招待">
      <template v-slot:content>
        <v-card-text class="mt-2">
          <CompanyUserForm
            ref="formRef"
            :userForm.sync="userForm"
            :selectableDepartments="selectableDepartments"
            @update:isValidForm="isValidForm = $event"
          />
        </v-card-text>
      </template>

      <template v-slot:action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="handleCancelClick" :loading="isLoading">
            キャンセル
          </v-btn>
          <v-btn color="primary" text @click="handleInviteClick" :loading="isLoading">
            作成する
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { computed, onBeforeMount, reactive, ref } from 'vue';
import { RoleId } from '@/lib/enum';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import CompanyUserForm from '@/views/components/views/company/CompanyUserForm.vue';
import { CompanyUserFormData, useUserComposable } from '@/views/composables/main/general/useUser';
import store from '@/store';
import { readDepartments } from '@/store/main/getters';
import { useDepartmentComposable } from '@/views/composables/main/general/useDepartment';

const { createCompanyUser } = useUserComposable();
const { getCompanyDepartments } = useDepartmentComposable();

const props = defineProps<{
  value: boolean;
}>();
const emits = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'invited'): void;
}>();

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
  roleId: RoleId.USER_VIEWER.value
});

const selectableDepartments = computed(() => {
  return readDepartments(store);
});

const model = computed({
  get: () => props.value,
  set: value => emits('input', value),
})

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
  model.value = false;
};

const handleInviteClick = async () => {
  formRef.value.validate();
  if (!isValidForm.value) {
    return;
  }
  isLoading.value =true;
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

onBeforeMount(async () => {
  await getCompanyDepartments();
});
</script>
<style scoped lang="scss">
</style>
