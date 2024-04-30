<template>
  <v-form ref="form" v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">メールアドレス</p>
    <v-text-field
      v-model="userForm.email"
      :rules="[required]"
      name="email"
      label="メールアドレス"
      type="text"
      outlined
      dense
      :readonly="isEdit"
      :disabled="isEdit"
    />

    <v-row>
      <v-col cols="4">
        <v-text-field
          v-model="userForm.lastName"
          :rules="[required]"
          label="姓"
          name="lastName"
          type="text"
          outlined
          dense
        />
      </v-col>
      <v-col cols="4">
        <v-text-field
          v-model="userForm.firstName"
          :rules="[required]"
          label="名"
          name="firstName"
          type="text"
          outlined
          dense
        />
      </v-col>
      <v-col cols="4">
        <v-text-field
          v-model="userForm.middleName"
          label="ミドルネーム"
          name="middleName"
          type="text"
          outlined
          dense
        />
      </v-col>
    </v-row>

    <p class="mb-0">部署</p>
    <v-autocomplete
      :items="selectableDepartments"
      v-model="userForm.departments"
      label="部署"
      dense
      outlined
      item-text="name"
      item-value="uuid"
      multiple
      return-object
    ></v-autocomplete>

    <p class="mb-0">役職</p>
    <v-text-field
      v-model="userForm.position"
      :rules="[required, isPositionName]"
      name="position"
      label="役職"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">電話番号</p>
    <v-text-field
      :value="parsePhone(userForm.phone, 'JP')"
      @input="userForm.phone = formatPhoneNumber($event, 'JP')"
      name="phone"
      label="電話番号"
      type="text"
      :rules="[required, phoneNumber]"
      outlined
      dense
    />

    <div class="d-flex align-start">
      <v-select
        class="role-select"
        v-model="userForm.roleId"
        :items="roleList"
        :rules="[required]"
        name="roleId"
        label="権限"
        outlined
        dense
      />
      <v-tooltip top>
        <template v-slot:activator="{ on, attrs }">
          <span class="ml-2 mt-2 permission-detail d-flex align-center" v-bind="attrs" v-on="on">
            <v-icon
              class="mr-1"
              color="primary"
              dark
              small
            >
              mdi-information-outline
            </v-icon>
            選択中の権限詳細を確認
          </span>
        </template>
        <div>
          <div v-if="userForm.roleId === RoleId.USER_VIEWER.value">
            <span class="font-weight-bold">{{ RoleId.USER_VIEWER.text }}</span>
            <ul class="permission" v-for="permission in ROLE_PERMISSIONS_DESCRIPTION[RoleId.USER_VIEWER.value]" :key="permission.feature">
              <li>
                <div class="feature">{{ permission.feature }}</div>
                <div class="action">{{ permission.actions.join(', ') }}</div>
              </li>
            </ul>
          </div>
          <div v-if="userForm.roleId === RoleId.USER_EDITOR.value">
            <span class="font-weight-bold">{{ RoleId.USER_EDITOR.text }}</span>
            <ul class="permission" v-for="permission in ROLE_PERMISSIONS_DESCRIPTION[RoleId.USER_EDITOR.value]" :key="permission.feature">
              <li>
                <div class="feature">{{ permission.feature }}</div>
                <div class="action">{{ permission.actions.join(', ') }}</div>
              </li>
            </ul>
          </div>
          <div v-if="userForm.roleId === RoleId.USER_ADMIN.value">
            <span class="font-weight-bold">{{ RoleId.USER_ADMIN.text }}</span>
            <ul class="permission" v-for="permission in ROLE_PERMISSIONS_DESCRIPTION[RoleId.USER_ADMIN.value]" :key="permission.feature">
              <li>
                <div class="feature">{{ permission.feature }}</div>
                <div class="action">{{ permission.actions.join(', ') }}</div>
              </li>
            </ul>
          </div>
        </div>
      </v-tooltip>
    </div>
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { CompanyUserFormData } from '@/views/composables/main/general/useUser';
import { Department } from '@/interfaces/model/general/department';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { roleList } from '@/lib/formItem';
import { RoleId } from '@/lib/enum';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import {
  required,
  phoneNumber,
  isPositionName,
} from '@/lib/rule';

defineProps<{
  isEdit?: boolean;
  userForm: CompanyUserFormData;
  selectableDepartments: Department[];
}>();
const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
}>();

const { ROLE_PERMISSIONS_DESCRIPTION } = usePermissionComposable();

const form = ref<any | null>(null);
const isValidForm = ref<boolean>(false);

const validate = () => {
  form.value.validate();
}
const resetValidation = () => {
  form.value.resetValidation();
}
const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

defineExpose({
  validate,
  resetValidation
});
</script>

<style lang="scss">
.role-select {
  max-width: 200px;
}
.permission-detail {
  font-size: 14px;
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
