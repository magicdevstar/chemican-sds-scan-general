<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-row align-center">
      <v-tooltip bottom>
        <template v-slot:activator="tooltipActivator">
          <v-btn
            :disabled="!hasPermission(P.USER_INVITE)"
            class="ml-5 custom-form-item"
            outlined
            v-on="{ ...tooltipActivator.on }"
            v-bind="{...tooltipActivator.attrs}"
            @click="isUserInviteDialogVisible = true"
          >
            <v-icon left>mdi-plus</v-icon>
            メンバーを追加する
          </v-btn>
        </template>
        <span>同じ企業のメンバーを招待します</span>
      </v-tooltip>
    </div>
    <div class="d-flex flex-column">
      <CompanyUsersTable
        @updateUser="updateUser"
        @regenerateActivationMail="postRegenerateActivationMail"
        :users.sync="users"
        :isLoading="isLoading"
        :selectableDepartments="selectableDepartments"
        @deleted="fetchUsers"
      />
    </div>
    <UserInviteDialog v-model="isUserInviteDialogVisible" @invited="fetchUsers" />
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue';
import store from '@/store';
import { dispatchGetCompanyDepartments } from '@/store/main/actionsMain';
import { readCompany, readDepartments } from '@/store/main/getters';
import CompanyUsersTable from '@/views/components/views/company/CompanyUsersTable.vue';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { useUserComposable } from '@/views/composables/main/general/useUser';
import UserInviteDialog from '@/views/components/views/company/users/UserInviteDialog.vue';

const {
  dialog,
  isValidForm,
  isLoading,
  users,
  regenerateActivationMail,
  getCompanyUser,
  updateUser,
} = useUserComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const isUserInviteDialogVisible = ref(false);

const selectableDepartments = computed(() => readDepartments(store));

const postRegenerateActivationMail = async (email: string): Promise<void> => {
  await regenerateActivationMail({
    email: email
  });
};

const fetchUsers = async () => {
  await getCompanyUser();
};

onMounted(async () => {
  await fetchUsers();
  await dispatchGetCompanyDepartments(store,  {
    companyId: readCompany(store)['uuid'],
  });
});
</script>
