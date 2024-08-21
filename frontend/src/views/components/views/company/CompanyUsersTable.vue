<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left">氏名</th>
          <th class="text-left">Email</th>
          <th class="text-left">部署</th>
          <th class="text-left">役職</th>
          <th class="text-left">電話番号</th>
          <th class="text-left">権限</th>
          <th class="text-left">作成日</th>
          <th class="text-left"></th>
        </tr>
      </thead>
      <tbody>
        <tr v-if="users.length === 0">
          <td colspan="8" class="text-center">該当するデータがありません</td>
        </tr>
        <tr
          v-for="user in users"
          :key="user.email"
          :class="{ 'table-row': hasPermission(P.USER_EDIT) }"
          @click.stop="showUserUpdateDialog(user)"
        >
          <td>
            <v-tooltip v-if="user.is_active" bottom>
              <template #activator="{ on, attrs }">
                <v-icon color="primary" v-bind="attrs" small v-on="on">
                  mdi-account-check
                </v-icon>
              </template>
              <span>アクティベート済みのユーザー</span>
            </v-tooltip>
            <v-tooltip v-else bottom>
              <template #activator="{ on, attrs }">
                <v-icon color="error" v-bind="attrs" small v-on="on">
                  mdi-alert
                </v-icon>
              </template>
              <span>アカウント登録完了が必要です</span>
            </v-tooltip>

            {{ `${user.last_name}${user.middle_name}${user.first_name}` }}
          </td>
          <td>{{ user.email }}</td>
          <td>{{ getJoinedDepartmentName(user.departments) }}</td>
          <td>{{ user.position }}</td>
          <td>{{ user.phone }}</td>
          <td>{{ RoleId.fromRoleId(user.role.id).text }}</td>
          <td>{{ formatDate(user.created_at) }}</td>
          <td>
            <div class="d-flex align-center justify-end">
              <v-tooltip bottom>
                <template #activator="tooltipActivator">
                  <v-btn
                    v-if="!isMyAccount(user.email) && !user.is_active"
                    :disabled="!hasPermission(P.USER_INVITE)"
                    class="ma-2"
                    icon
                    x-small
                    color="primary"
                    v-bind="{ ...tooltipActivator.attrs }"
                    v-on="{ ...tooltipActivator.on }"
                    @click.stop="showSendActivationDialog(user)"
                  >
                    <v-icon>mdi-account-sync</v-icon>
                  </v-btn>
                </template>
                <span>このユーザーにアカウント登録完了メールを再送信する</span>
              </v-tooltip>
              <v-tooltip bottom>
                <template #activator="tooltipActivator">
                  <v-btn
                    v-if="!isMyAccount(user.email)"
                    :disabled="!hasPermission(P.USER_DELETE)"
                    class="ma-2"
                    icon
                    x-small
                    color="error"
                    v-bind="{ ...tooltipActivator.attrs }"
                    v-on="{ ...tooltipActivator.on }"
                    @click.stop="showDeleteDialog(user)"
                  >
                    <v-icon>mdi-delete</v-icon>
                  </v-btn>
                </template>
                <span>このユーザーを削除</span>
              </v-tooltip>
            </div>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
    <UserUpdateDialog
      v-model="isUserUpdateDialogVisible"
      :user="targetUser"
      :selectable-departments="selectableDepartments"
      @updated="emits('updated')"
    />
    <UserDeleteDialog
      v-model="isUserDeleteDialogVisible"
      :user="targetUser"
      @delete="deleteUser"
    />
    <UserSendActivationDialog
      v-model="isUserSendActivationDialogVisible"
      :user="targetUser"
      @send="sendActivationMail"
    />
  </div>
</template>

<script setup lang="ts">
import { PropType, ref } from 'vue';
import { DateTime } from 'luxon';

import { store } from '@/store/index';
import { readUserProfile } from '@/store/main/getters';
import { User } from '@/interfaces/vuex/user';
import { getJoinedDepartmentName } from '@/utils/string';
import { RoleId } from '@/lib/enum';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { Department } from '@/interfaces/model/general/department';
import UserUpdateDialog from '@/views/components/views/company/users/UserUpdateDialog.vue';
import UserDeleteDialog from '@/views/components/views/company/users/UserDeleteDialog.vue';
import UserSendActivationDialog from '@/views/components/views/company/users/UserSendActivationDialog.vue';
import { useUserComposable } from '@/views/composables/main/general/useUser';

defineProps({
  users: {
    type: Array as PropType<User[]>,
    default: () => [],
    required: true,
  },
  selectableDepartments: {
    type: Array as PropType<Department[]>,
    default: () => [],
    required: true,
  },
});

const emits = defineEmits<{
  (
    e: 'updateUser',
    data: { userId: string; departments: Department[]; roleId: number }
  ): void;
  (e: 'deleted'): void;
  (e: 'updated'): void;
}>();

const isUserDeleteDialogVisible = ref(false);
const isUserUpdateDialogVisible = ref(false);
const isUserSendActivationDialogVisible = ref(false);
const targetUser = ref<User>();

const { deleteCompanyUser, regenerateActivationMail } = useUserComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const formatDate = (dateTime: string): string => {
  return DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日');
};

const isMyAccount = (email: string): boolean => {
  const myEmail = readUserProfile(store)['email'];
  return myEmail == email;
};

const sendActivationMail = async (email: string) => {
  await regenerateActivationMail({ email });
};

const deleteUser = async (email: string) => {
  await deleteCompanyUser(email);
  emits('deleted');
};

const showSendActivationDialog = (user: User) => {
  if (!hasPermission(P.USER_INVITE)) {
    return;
  }
  isUserSendActivationDialogVisible.value = true;
  targetUser.value = { ...user };
};

const showDeleteDialog = (user: User) => {
  if (!hasPermission(P.USER_DELETE)) {
    return;
  }
  isUserDeleteDialogVisible.value = true;
  targetUser.value = { ...user };
};

const showUserUpdateDialog = (user: User) => {
  if (!hasPermission(P.USER_EDIT)) {
    return;
  }
  isUserUpdateDialogVisible.value = true;
  targetUser.value = { ...user };
};
</script>
<style scoped lang="scss">
.table-row {
  cursor: pointer;
}
</style>
