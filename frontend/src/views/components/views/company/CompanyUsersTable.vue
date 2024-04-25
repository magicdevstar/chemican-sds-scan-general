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
        <tr v-for="(user, index) in users" :key="user.email" :class="{ 'table-row': hasPermission(P.USER_EDIT) }"
          @click.stop="openUserEditDialog(user)">
          <td>
            <v-tooltip v-if="user.is_active" bottom>
              <template v-slot:activator="{ on, attrs }">
                <v-icon color="primary" v-bind="attrs" v-on="on" small>
                  mdi-account-check
                </v-icon>
              </template>
              <span>アクティベート済みのユーザー</span>
            </v-tooltip>
            <v-tooltip v-else bottom>
              <template v-slot:activator="{ on, attrs }">
                <v-icon color="error" v-bind="attrs" v-on="on" small>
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
              <v-dialog v-if="!isMyAccount(user.email) && !user.is_active" :value="user.activationDialog" width="500"
                :retain-focus="false">
                <template v-slot:activator="dialogActivator">
                  <v-tooltip bottom>
                    <template v-slot:activator="tooltipActivator">
                      <v-btn :disabled="!hasPermission(P.USER_INVITE)" class="ma-2" icon x-small color="primary"
                        v-on="{ ...tooltipActivator.on, ...dialogActivator.on }" @click="openActivationDialog(index)"
                        v-bind="{
            ...tooltipActivator.attrs,
            ...dialogActivator.attrs,
          }">
                        <v-icon>mdi-account-sync</v-icon>
                      </v-btn>
                    </template>
                    <span>このユーザーにアカウント登録完了メールを再送信する</span>
                  </v-tooltip>
                </template>

                <v-card>
                  <v-card-title class="text-h5 lighten-2">
                    アカウント登録完了用メールを再送信しますか？
                  </v-card-title>

                  <v-card-text>
                    「送信する」をクリックすると、以下のメールアドレスにアカウント登録完了用のメールが送信されます。<br />
                    <br />
                    氏名:
                    {{ `${user.last_name} ${user.middle_name} ${user.first_name}`
                    }}<br />
                    Email: {{ user.email }}<br />
                    <br />
                    ※ 送信後は24時間以内にアカウント登録完了を完了してください。<br />
                  </v-card-text>

                  <v-divider></v-divider>

                  <v-card-actions>
                    <v-spacer></v-spacer>
                    <v-btn color="cancel" text @click="closeActivationDialog(index)">
                      キャンセル
                    </v-btn>
                    <v-btn color="primary" text @click="
            regenerateActivationMail(user.email),
            closeActivationDialog(index)
            ">
                      送信する
                    </v-btn>
                  </v-card-actions>
                </v-card>
              </v-dialog>
              <v-dialog v-if="!isMyAccount(user.email)" :value="user.dialog" width="500" :retain-focus="false">
                <template v-slot:activator="dialogActivator">
                  <v-tooltip bottom>
                    <template v-slot:activator="tooltipActivator">
                      <v-btn :disabled="!hasPermission(P.USER_DELETE)" class="ma-2" icon x-small color="error"
                        v-on="{ ...tooltipActivator.on, ...dialogActivator.on }" @click="openDialog(index)" v-bind="{
            ...tooltipActivator.attrs,
            ...dialogActivator.attrs,
          }">
                        <v-icon>mdi-delete</v-icon>
                      </v-btn>
                    </template>
                    <span>このユーザーを削除</span>
                  </v-tooltip>
                </template>

                <v-card>
                  <v-card-title class="text-h5 lighten-2">
                    ユーザーを削除しますか？
                  </v-card-title>

                  <v-card-text> この操作は取り消すことができません </v-card-text>

                  <v-divider></v-divider>

                  <v-card-actions>
                    <v-btn color="error" text @click="deleteCompanyUser(user.email)">
                      削除する
                    </v-btn>
                    <v-spacer></v-spacer>
                    <v-btn color="primary" text @click="closeDialog(index)">
                      キャンセル
                    </v-btn>
                  </v-card-actions>
                </v-card>
              </v-dialog>
            </div>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
    <v-dialog v-if="targetUser" v-model="showRoleDialog" width="500" :retain-focus="false"
      @click:outside="closeRoleDialog">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          ユーザー情報を変更
        </v-card-title>
        <v-card-text>
          <CompanyUserEditForm
            :user="targetUser"
            :selectableDepartments="selectableDepartments"
            :isValidForm="isUserEditFormValid"
            @update:isValidForm="isUserEditFormValid = $event" />
          <div class="permission-detail">
            <v-list-item>
              <v-list-item-content>
                <v-list-item-title>{{ RoleId.USER_VIEWER.text }}</v-list-item-title>
                <v-list-item-subtitle>
                  <div class="permission" v-for="(permission, index) in ROLE_PERMISSIONS[RoleId.USER_VIEWER.value]"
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
                  <div class="permission" v-for="(permission, index) in ROLE_PERMISSIONS[RoleId.USER_EDITOR.value]"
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
                  <div class="permission" v-for="(permission, index) in ROLE_PERMISSIONS[RoleId.USER_ADMIN.value]"
                    :key="index">
                    <div class="feature">{{ permission.feature }}</div>
                    <div class="action">{{ permission.actions.join(', ') }}</div>
                  </div>
                </v-list-item-subtitle>
              </v-list-item-content>
            </v-list-item>
          </div>
        </v-card-text>

        <v-divider></v-divider>

        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeRoleDialog">
            キャンセル
          </v-btn>
          <v-btn color="primary" text @click="updateCompanyUser(targetUser.uuid, targetUser.departments, targetUser.role_id)">
            更新する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { PropType, ref } from 'vue';
import { DateTime } from 'luxon';

import { store } from '@/store/index';
import { readUserProfile } from '@/store/main/getters';
import { User } from '@/interfaces/vuex/user';
import { getJoinedDepartmentName } from '@/utils/string';
import CompanyUserEditForm from '@/views/components/views/company/CompanyUserEditForm.vue';
import { RoleId } from '@/lib/enum';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { Department } from '@/interfaces/model/general/department';

const ROLE_PERMISSIONS = {
  [RoleId.USER_VIEWER.value]: [
    {
      feature: 'SDS',
      actions: ['閲覧']
    },
    {
      feature: 'チェックリスト',
      actions: ['閲覧']
    },
  ],
  [RoleId.USER_EDITOR.value]: [
    {
      feature: 'SDS',
      actions: ['閲覧', '編集', '削除', 'アップロード', 'エクスポート', '再データ化依頼']
    },
    {
      feature: 'チェックリスト',
      actions: ['閲覧', 'エクスポート']
    },
    {
      feature: 'CREATE SIMPLE',
      actions: ['ダウンロード']
    },
    {
      feature: 'タグ',
      actions: ['作成', '編集', '削除']
    },
  ],
  [RoleId.USER_ADMIN.value]: [
    {
      feature: 'SDS',
      actions: ['閲覧', '編集', '削除', 'アップロード', 'エクスポート', '再データ化依頼']
    },
    {
      feature: 'チェックリスト',
      actions: ['閲覧', 'エクスポート', 'リクエスト']
    },
    {
      feature: 'CREATE SIMPLE',
      actions: ['ダウンロード']
    },
    {
      feature: 'タグ',
      actions: ['作成', '編集', '削除']
    },
    {
      feature: 'ホワイトリストIPアドレス',
      actions: ['作成', '削除']
    },
    {
      feature: '部署',
      actions: ['作成', '編集', '削除']
    },
    {
      feature: 'ユーザー',
      actions: ['招待', '編集', '削除']
    },
    {
      feature: '会社',
      actions: ['編集']
    }
  ],
};

const props = defineProps({
  users: {
    type: Array as PropType<Array<User & { dialog: boolean; activationDialog: boolean }>>,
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
  (e: 'deleteCompanyUser', email: string): void;
  (e: 'updateUser', data: { userId: string, departments: Department[], roleId: number }): void;
  (e: 'regenerateActivationMail', email: string): void;
  (e: 'update:users', users: Array<User & { dialog: boolean; activationDialog: boolean }>): void;
}>();

const showRoleDialog = ref(false);
const isUserEditFormValid = ref(false);
const targetUser = ref<User>();

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const formatDate = (dateTime: string): string => {
  return DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日');
};

const isMyAccount = (email: string): boolean => {
  const myEmail = readUserProfile(store)['email'];
  return myEmail == email;
};

const deleteCompanyUser = (email: string): void => {
  emits('deleteCompanyUser', email);
};

const updateCompanyUser = (userId: string, departments: Department[], roleId: number): void => {
  emits('updateUser', { userId, departments, roleId });
  closeRoleDialog();
};

const regenerateActivationMail = (email: string): void => {
  emits('regenerateActivationMail', email);
};

const openDialog = (index: number): void => {
  const newUsers = [...props.users];
  newUsers[index].dialog = true;

  emits('update:users', newUsers);
};

const closeDialog = (index: number): void => {
  const newUsers = [...props.users];
  newUsers[index].dialog = false;

  emits('update:users', newUsers);
};

const openActivationDialog = (index: number): void => {
  const newUsers = [...props.users];
  newUsers[index].activationDialog = true;

  emits('update:users', newUsers);
};

const closeActivationDialog = (index: number): void => {
  const newUsers = [...props.users];
  newUsers[index].activationDialog = false;

  emits('update:users', newUsers);
};

const openUserEditDialog = (user: User) => {
  if (!hasPermission(P.USER_EDIT)) {
    return;
  }
  showRoleDialog.value = true;
  targetUser.value = { ...user };
}

const closeRoleDialog = () => {
  showRoleDialog.value = false;
  targetUser.value = undefined;
}

</script>
<style scoped lang="scss">
.table-row {
  cursor: pointer;
}

.permission-detail {
  display: flex-start;
}

.permission {
  margin-left: 8px;
  margin-bottom: 4px;

  .feature {
    font-weight: bold;
  }

  .action {
    font-size: .8rem;
    margin-left: 8px;
  }
}
</style>
