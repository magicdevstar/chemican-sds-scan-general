<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left">{{ $t(sharedMessages.fullName) }}</th>
          <th class="text-left">{{ $t(sharedMessages.email) }}</th>
          <th class="text-left">{{ $t(sharedMessages.department) }}</th>
          <th class="text-left">{{ $t(sharedMessages.position) }}</th>
          <th class="text-left">{{ $t(sharedMessages.phoneNumber) }}</th>
          <th class="text-left">{{ $t(sharedMessages.role) }}</th>
          <th class="text-left">
            {{ $t(sharedMessages.analaysisResultEmail) }}
          </th>
          <th class="text-left">{{ $t(sharedMessages.creationDate) }}</th>
          <th v-if="hasPermission(P.USER_READ_2FA_INFO)" class="text-left">
            {{ $t(sharedMessages.twoFactorAuthentication) }}
          </th>
        </tr>
      </thead>
      <tbody>
        <!-- Display message when there are no users -->
        <tr v-if="users.length === 0">
          <td colspan="7" class="text-center">
            {{ $t(sharedMessages.noDataText) }}
          </td>
        </tr>
        <!-- Iterate over users -->
        <tr
          v-for="user in users"
          v-else
          :key="user.email"
          class="hover-row"
          :class="{ hovered: highlightRow === user.email }"
          @mouseover="highlightRow = user.email"
          @mouseleave="highlightRow = ''"
        >
          <!-- Name Column with Activation Icon -->
          <td class="first-two-cols">
            <v-tooltip bottom>
              <template #activator="{ on, attrs }">
                <v-icon
                  v-if="user.is_active"
                  color="primary"
                  small
                  v-bind="attrs"
                  v-on="on"
                >
                  mdi-account-check
                </v-icon>
                <v-icon v-else color="error" small v-bind="attrs" v-on="on">
                  mdi-alert
                </v-icon>
              </template>
              <span v-if="user.is_active">{{ $t(m.activatedUser) }}</span>
              <span v-else>{{ $t(m.activationNeeded) }}</span>
            </v-tooltip>
            {{ `${user.last_name}${user.middle_name}${user.first_name}` }}
          </td>

          <!-- Email Column -->
          <td
            class="first-two-cols"
            :class="{ clickable: hasPermission(P.USER_EDIT) }"
            @click.stop="
              hasPermission(P.USER_EDIT) && showUserUpdateDialog(user)
            "
          >
            {{ user.email }}
          </td>

          <!-- The rest of the columns are always rendered.
             We'll rely on CSS to make them transparent when hovered. -->
          <td>{{ getJoinedDepartmentName(user.departments) }}</td>
          <td>{{ user.position }}</td>
          <td>{{ user.phone }}</td>
          <td>{{ $t(RoleId.fromRoleId(user.role.id).messageId) }}</td>
          <td>{{ formatDeliveryRequestStatus(user.is_subscribe) }}</td>
          <td>{{ formatToDate(user.created_at) }}</td>
          <td v-if="hasPermission(P.USER_READ_2FA_INFO)">
            <span v-if="user.sms_code_enabled" class="tfa-tag">
              {{ $t(m.smsAuthEnabled) }}
            </span>
            <span v-if="user.totp_enabled" class="tfa-tag">
              {{ $t(m.totpEnabled) }}
            </span>
            <span
              v-if="!user.sms_code_enabled && !user.totp_enabled"
              class="no-tfa-tag"
            >
              {{ $t(sharedMessages.disabled) }}
            </span>
          </td>

          <!-- Action buttons overlay (absolutely positioned) -->
          <div class="hover-buttons-overlay">
            <div class="row-buttons">
              <!-- For Deactivated Users -->
              <template v-if="!user.is_active">
                <button
                  v-if="hasPermission(P.USER_INVITE)"
                  class="action-btn white-btn"
                  @click.stop="showSendActivationDialog(user)"
                >
                  {{ $t(m.resendActivationEmail) }}
                </button>
                <button
                  v-if="
                    hasPermission(P.USER_DELETE) && !isMyAccount(user.email)
                  "
                  class="action-btn red-btn"
                  @click.stop="showDeleteDialog(user)"
                >
                  {{ $t(m.deleteUser) }}
                </button>
              </template>
              <!-- For Activated Users -->
              <template v-else>
                <button
                  v-if="hasPermission(P.USER_EDIT)"
                  class="action-btn green-btn"
                  @click.stop="showUserUpdateDialog(user)"
                >
                  {{ $t(m.editingUserInfo) }}
                </button>
                <button
                  v-if="hasPermission(P.USER_EDIT)"
                  class="action-btn white-btn"
                  @click.stop="showPasswordResetDialog(user)"
                >
                  {{ $t(sharedMessages.passwordReset) }}
                </button>
                <button
                  v-if="
                    hasPermission(P.USER_DELETE) && !isMyAccount(user.email)
                  "
                  class="action-btn red-btn"
                  @click.stop="showDeleteDialog(user)"
                >
                  {{ $t(m.deleteUserAction) }}
                </button>
              </template>
            </div>
          </div>
        </tr>
      </tbody>
    </v-simple-table>

    <!-- Dialog components -->
    <UserUpdateDialog
      v-model="isUserUpdateDialogVisible"
      :user="targetUser"
      :selectable-departments="selectableDepartments"
      @updated="onUserUpdated"
    />
    <UserDeleteDialog
      v-model="isUserDeleteDialogVisible"
      :user="targetUser"
      @delete="onUserDeleted"
    />
    <UserSendActivationDialog
      v-model="isUserSendActivationDialogVisible"
      :user="targetUser"
      @send="sendActivationMail"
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
import { defineMessages } from '@/lib/i18n';

import { store } from '@/store/index';
import { readAssertedUserProfile } from '@/store/main/getters';
import { User } from '@/interfaces/vuex/user';
import { getJoinedDepartmentName } from '@/utils/string';
import { formatToDate } from '@/utils/datetime';
import { RoleId } from '@/lib/enum';
import { usePermissionComposable } from '@/composables/usePermission';
import { Department } from '@/interfaces/model/general/department';
import UserUpdateDialog from '@/views/pages/companyUsers/UserUpdateDialog.vue';
import UserDeleteDialog from '@/views/pages/companyUsers/UserDeleteDialog.vue';
import UserSendActivationDialog from '@/views/pages/companyUsers/UserSendActivationDialog.vue';
import UserPasswordResetDialog from '@/views/pages/companyUsers/UserPasswordResetDialog.vue';
import { useUserComposable } from '@/composables/useUser';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  activatedUser: 'アクティベート済みのユーザー',
  activationNeeded: 'アカウント登録完了が必要です',
  resendActivationEmail: 'このユーザーにアカウント登録完了メールを再送信する',
  deleteUser: 'このユーザーを削除',
  editingUserInfo: 'ユーザー情報の編集',
  deleteUserAction: 'ユーザーの削除',
  smsAuthEnabled: 'SMS認証設定済み',
  totpEnabled: '認証アプリ設定済み',
});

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
const isUserSendActivationDialogVisible = ref(false);
const isPasswordResetDialogVisible = ref(false);
const targetUser = ref<User | null>(null);

const { deleteCompanyUser, regenerateActivationMail } = useUserComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const handlePasswordReset = (userId: string) => {
  console.log('Password reset initiated for user ID:', userId);
};

const showSendActivationDialog = (user: User) => {
  if (!hasPermission(P.USER_INVITE)) {
    return;
  }
  targetUser.value = { ...user };
  isUserSendActivationDialogVisible.value = true;
};

const showPasswordResetDialog = (user: User) => {
  if (!hasPermission(P.USER_EDIT)) {
    return;
  }
  targetUser.value = { ...user };
  isPasswordResetDialogVisible.value = true;
};

const onUserUpdated = () => {
  emits('updated');
};

const onUserDeleted = async (email: string) => {
  await deleteCompanyUser(email);
  emits('deleted');
};

const isMyAccount = (email: string): boolean => {
  const myEmail = readAssertedUserProfile(store)['email'];
  return myEmail == email;
};

const sendActivationMail = async (email: string) => {
  await regenerateActivationMail({ email });
};

const showDeleteDialog = (user: User) => {
  // If it's the current user's own account, don't show the delete dialog
  if (!hasPermission(P.USER_DELETE) || isMyAccount(user.email)) {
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

const formatDeliveryRequestStatus = (
  isAnlaysisEmailDeliveryRequested: boolean
) => {
  return isAnlaysisEmailDeliveryRequested
    ? $t(sharedMessages.subscribe)
    : $t(sharedMessages.unsubscribe);
};
</script>

<style scoped lang="scss">
.hover-row {
  cursor: pointer;
  position: relative;
  //ref: https://mtsknn.fi/blog/relative-tr-in-safari/#step-2-still-too-big
  transform: translate(0);
  clip-path: inset(0);
}

.hover-row.hovered {
  /* Only make columns after the second one transparent */
  td:nth-child(n + 3) {
    color: transparent;
  }

  /* Give the first two columns a greenish background on hover */
  .first-two-cols {
    background-color: #d9f2ea;
  }
}

.first-two-cols {
  position: relative;
  z-index: 2;
  background: #fff;
}

.hover-buttons-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  min-height: 48px;
  background-color: #d9f2ea;
  z-index: 1;
  display: flex;
  justify-content: flex-end;
  align-items: center;
  padding-right: 1rem;
  visibility: hidden;
}

.hover-row.hovered .hover-buttons-overlay {
  visibility: visible;
}

/* Add spacing between buttons */
.row-buttons {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 0.5rem;
}

/* Style for clickable email cells */
.clickable {
  cursor: pointer;
  color: var(--chemican-green, #0f8277);
}

.clickable:hover {
  text-decoration: underline;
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
  background-color: var(--chemican-green, #0f8277);
  color: white;
}

.white-btn {
  background-color: #ffffff;
  color: var(--chemican-green, #0f8277);
  border: 1px solid #ccc;
}

.red-btn {
  background-color: var(--standart-theme-error, #ff5252);
  color: white;
}

.text-active {
  color: green;
}

.text-inactive {
  color: rgba(0, 0, 0, 0.38);
}

.tfa-tag,
.no-tfa-tag {
  font-size: 12px;
  font-weight: 400;
  padding: 2px 4px;
  margin-right: 6px;
  border-radius: 4px;
}
.tfa-tag {
  background-color: #d3f0e6;
}
.no-tfa-tag {
  background-color: #f0d3d3;
}
</style>
