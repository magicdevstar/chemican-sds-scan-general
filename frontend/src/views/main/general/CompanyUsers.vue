<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-row align-center">
      <v-tooltip bottom>
        <template #activator="tooltipActivator">
          <v-btn
            :disabled="!hasPermission(P.USER_INVITE)"
            class="ml-5 custom-form-item primary--text"
            outlined
            v-bind="{ ...tooltipActivator.attrs }"
            v-on="{ ...tooltipActivator.on }"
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
        :users.sync="users"
        :selectable-departments="selectableDepartments"
        @deleted="fetchUsers"
        @updated="fetchUsers"
      />
    </div>
    <UserInviteDialog
      v-model="isUserInviteDialogVisible"
      :selectable-departments="selectableDepartments"
      @invited="fetchUsers"
    />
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

const { users, getCompanyUser } = useUserComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const isUserInviteDialogVisible = ref(false);

const selectableDepartments = computed(() => readDepartments(store));

const fetchUsers = async () => {
  await getCompanyUser();
};

onMounted(async () => {
  await fetchUsers();
  await dispatchGetCompanyDepartments(store, {
    companyId: readCompany(store)['uuid'],
  });
});
</script>
