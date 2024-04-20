<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-row align-center">
      <v-dialog v-model="dialog" width="500" :retain-focus="false">
        <template v-slot:activator="dialogActivator">
          <v-tooltip bottom>
            <template v-slot:activator="tooltipActivator">
              <v-btn
                :disabled="!hasPermission(P.USER_INVITE)"
                class="ml-5 custom-form-item"
                outlined
                v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                v-bind="{
                  ...tooltipActivator.attrs,
                  ...dialogActivator.attrs,
                }"
              >
                <v-icon left>mdi-plus</v-icon>
                メンバーを追加する
              </v-btn>
            </template>
            <span>同じ企業のメンバーを招待します</span>
          </v-tooltip>
        </template>

        <v-card>
          <v-card-title class="text-h5 lighten-2">
            ユーザーを招待
          </v-card-title>
          <v-card-text>
            <CompanyUserForm
              :email.sync="newUserForm.email"
              :firstName.sync="newUserForm.firstName"
              :lastName.sync="newUserForm.lastName"
              :middleName.sync="newUserForm.middleName"
              :departments.sync="newUserForm.departments"
              :position.sync="newUserForm.position"
              :phone.sync="newUserForm.phone"
              :roleId.sync="newUserForm.roleId"
              :selectableDepartments="selectableDepartments"
              @update:isValidForm="isValidForm = $event"
            />
          </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="dialog = false">
              キャンセル
            </v-btn>
            <v-btn color="primary" text @click="createCompanyUser">
              作成する
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>
    </div>
    <div class="d-flex flex-column">
      <CompanyUsersTable
        @deleteCompanyUser="deleteCompanyUser"
        @updateUserRole="updateUserRole"
        @regenerateActivationMail="postRegenerateActivationMail"
        :users.sync="users"
        :isLoading="isLoading"
        :selectableDepartments="selectableDepartments"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue';
import store from '@/store';
import { dispatchGetCompanyDepartments } from '@/store/main/actionsMain';
import { readCompany, readDepartments } from '@/store/main/getters';

import CompanyUserForm from '@/views/components/views/company/CompanyUserForm.vue';
import CompanyUsersTable from '@/views/components/views/company/CompanyUsersTable.vue';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { useUserComposable } from '@/views/composables/main/general/useUser';

const {
  dialog,
  isValidForm,
  isLoading,
  users,
  newUserForm,
  regenerateActivationMail,
  getCompanyUser,
  createCompanyUser,
  deleteCompanyUser,
  updateUserRole,
} = useUserComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const selectableDepartments = computed(() => readDepartments(store));

const postRegenerateActivationMail = async (email: string): Promise<void> => {
  await regenerateActivationMail({
    email: email
  });
};

onMounted(async () => {
  await getCompanyUser();
  await dispatchGetCompanyDepartments(store,  {
    companyId: readCompany(store)['uuid'],
  });
});
</script>
