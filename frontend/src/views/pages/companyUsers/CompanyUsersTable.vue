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
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="user in users"
          :key="user.email"
          class="hover-row"
          @mouseover="highlightRow = user.email"
          @mouseleave="highlightRow = ''"
      >
        <!-- First two columns always visible -->
        <td>{{ `${user.last_name}${user.middle_name}${user.first_name}` }}</td>
        <td
            :class="{ clickable: hasPermission(P.USER_EDIT) }"
            @click.stop="showUserUpdateDialog(user)"
        >
          {{ user.email }}
        </td>

        <!-- Data cells or hover overlay -->
        <!-- Show data cells if not hovering or if user lacks permissions -->
        <td v-if="highlightRow !== user.email || !canShowActions()">
          {{ getJoinedDepartmentName(user.departments) }}
        </td>
        <td v-if="highlightRow !== user.email || !canShowActions()">
          {{ user.position }}
        </td>
        <td v-if="highlightRow !== user.email || !canShowActions()">
          {{ user.phone }}
        </td>
        <td v-if="highlightRow !== user.email || !canShowActions()">
          {{ RoleId.fromRoleId(user.role.id).text }}
        </td>
        <td v-if="highlightRow !== user.email || !canShowActions()">
          {{ formatDate(user.created_at) }}
        </td>

        <!-- Hover overlay with buttons (only if user has permissions) -->
        <td
            v-else
            colspan="5"
            class="hover-buttons-cell"
        >
          <div class="row-buttons">
            <!-- Only render buttons for which the user has permissions -->
            <button
                v-if="hasPermission(P.USER_EDIT)"
                class="action-btn green-btn"
                @click.stop="showUserUpdateDialog(user)"
            >
              ユーザー情報の編集
            </button>
            <button
                v-if="hasPermission(P.USER_EDIT)"
                class="action-btn white-btn"
                @click.stop="showPasswordResetDialog(user)"
            >
              パスワードの再発行
            </button>
            <button
                v-if="hasPermission(P.USER_DELETE)"
                class="action-btn red-btn"
                @click.stop="showDeleteDialog(user)"
              >
                ユーザーの削除
              </button>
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
    <UserPasswordResetDialog
      v-model="isPasswordResetDialogVisible"
      :user-id="targetUser?.uuid || ''"
      :user-email="targetUser?.email || ''"
      @reset="handlePasswordReset"
      @input="isPasswordResetDialogVisible = false"
    />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { User } from '@/interfaces/vuex/user';
import { getJoinedDepartmentName } from '@/utils/string';
import { RoleId } from '@/lib/enum';
import { usePermissionComposable } from '@/composables/usePermission';
import { Department } from '@/interfaces/model/general/department';
import UserUpdateDialog from '@/views/pages/companyUsers/UserUpdateDialog.vue';
import UserDeleteDialog from '@/views/pages/companyUsers/UserDeleteDialog.vue';
import UserPasswordResetDialog from '@/views/pages/companyUsers/UserPasswordResetDialog.vue';
import { useUserComposable } from '@/composables/useUser';

defineProps<{
  users: User[];
  selectableDepartments: Department[];
}>();

const emits = defineEmits<{
  (
    e: 'updateUser',
    data: { userId: string; departments: Department[]; roleId: number }
  ): void;
  (e: 'deleted'): void;
  (e: 'updated'): void;
}>();

const highlightRow = ref('');
const isUserDeleteDialogVisible = ref(false);
const isUserUpdateDialogVisible = ref(false);
const isPasswordResetDialogVisible = ref(false);
const targetUser = ref<User>();

const { deleteCompanyUser } = useUserComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const deleteUser = async (email: string) => {
  await deleteCompanyUser(email);
  emits('deleted');
};

const showPasswordResetDialog = (user: User) => {
  if (!hasPermission(P.USER_EDIT)) {
    return;
  }
  targetUser.value = { ...user };
  isPasswordResetDialogVisible.value = true;
};

const handlePasswordReset = (userId: string) => {
  console.log('Password reset initiated for user ID:', userId);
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

// Function to check if any action buttons should be shown
const canShowActions = () => {
  return hasPermission(P.USER_EDIT) || hasPermission(P.USER_DELETE);
};
</script>

<style scoped lang="scss">
.hover-row {
  cursor: pointer;
  background-color: transparent;
}
.hover-buttons-cell {
  background-color: #d9f2ea;
  position: relative;
  text-align: right;
  padding-right: 1rem;
}
.row-buttons {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 1rem;
}
.action-btn {
  font-size: 14px;
  padding: 7px 15px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  transition: transform 0.3s ease, background-color 0.3s ease;
}
.green-btn {
<<<<<<< HEAD
  background-color: var(--chemican-green, #0f8277);
=======
  background-color: var(--chemican-green, #0F8277);
>>>>>>> 4a1ec333 (feat: disable update/edit/delete visibility for non admin users.)
  color: white;
}
.white-btn {
  background-color: #ffffff;
<<<<<<< HEAD
  color: var(--chemican-green, #0f8277);
=======
  color: var(--chemican-green, #0F8277);
>>>>>>> 4a1ec333 (feat: disable update/edit/delete visibility for non admin users.)
  border: 1px solid #ccc;
}
.red-btn {
  background-color: var(--standart-theme-error, #ff5252);
  color: white;
}
</style>