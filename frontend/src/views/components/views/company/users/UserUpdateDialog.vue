<template>
  <v-dialog v-model="value" width="500" :retain-focus="false" @click:outside="closeDialog" :persistent="isLoading">
    <BaseFormCard header="ユーザー情報を変更">
      <template v-slot:content>
        <v-card-text class="mt-2">
          <CompanyUserForm
            ref="formRef"
            :userForm.sync="userForm"
            :selectableDepartments="selectableDepartments"
            @update:isValidForm="isValidForm = $event"
          />
        </v-card-text>
        <div class="permission-detail">
          <v-list-item>
            <v-list-item-content>
              <v-list-item-title>{{ RoleId.USER_VIEWER.text }}</v-list-item-title>
              <v-list-item-subtitle>
                <div class="permission" v-for="(permission, index) in ROLE_PERMISSIONS_DESCRIPTION[RoleId.USER_VIEWER.value]"
                     :key="index">
                  <div class="feature">{{ permission.feature }}</div>
                  <div class="action">{{ permission.actions.join(', ') }}</div>
                </div>
              </v-list-item-subtitle>
            </v-list-item-content>
          </v-list-item>
          <v-list-item>
            <v-list-item-content>
              <v-list-item-title>{{ RoleId.USER_EDITOR.text }}</v-list-item-title>
              <v-list-item-subtitle>
                <div class="permission" v-for="(permission, index) in ROLE_PERMISSIONS_DESCRIPTION[RoleId.USER_EDITOR.value]"
                     :key="index">
                  <div class="feature">{{ permission.feature }}</div>
                  <div class="action">{{ permission.actions.join(', ') }}</div>
                </div>
              </v-list-item-subtitle>
            </v-list-item-content>
          </v-list-item>
          <v-list-item>
            <v-list-item-content>
              <v-list-item-title>{{ RoleId.USER_ADMIN.text }}</v-list-item-title>
              <v-list-item-subtitle>
                <div class="permission" v-for="(permission, index) in ROLE_PERMISSIONS_DESCRIPTION[RoleId.USER_ADMIN.value]"
                     :key="index">
                  <div class="feature">{{ permission.feature }}</div>
                  <div class="action">{{ permission.actions.join(', ') }}</div>
                </div>
              </v-list-item-subtitle>
            </v-list-item-content>
          </v-list-item>
        </div>
      </template>

      <template v-slot:action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="handleCancelClick" :loading="isLoading">
            キャンセル
          </v-btn>
          <v-btn color="primary" text @click="handleUpdateClick" :loading="isLoading">
            更新する
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { User } from '@/interfaces/vuex/user';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { computed, reactive, ref, watch } from 'vue';
import { RoleId } from '@/lib/enum';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import CompanyUserForm from '@/views/components/views/company/CompanyUserForm.vue';
import { CompanyUserFormData, useUserComposable } from '@/views/composables/main/general/useUser';
import { Department } from '@/interfaces/model/general/department';

const { updateUser } = useUserComposable();
const { ROLE_PERMISSIONS_DESCRIPTION } = usePermissionComposable();

const props = defineProps<{
  value: boolean;
  user?: User;
  selectableDepartments: Department[];
}>();
const emits = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'updated'): void;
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

const handleUpdateClick = async () => {
  formRef.value.validate();
  if (!isValidForm.value) {
    return;
  }
  try {
    isLoading.value =true;
    await updateUser(props.user?.uuid || '', {
      firstName: userForm.firstName,
      lastName: userForm.lastName,
      middleName: userForm.middleName,
      position: userForm.position,
      phone: userForm.phone,
      departments: userForm.departments,
      roleId: userForm.roleId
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

watch(() => props.user, (newValue) => {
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
  userForm.phone = newValue.phone;
  userForm.roleId = newValue.role_id;
});
</script>
<style scoped lang="scss">
</style>
