<template>
  <v-form
    ref="form"
    v-model="isValidForm"
    class="pt-4"
    @input="updateIsValidForm"
  >
    <v-text-field
      v-model="localUserForm.email"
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
          v-model="localUserForm.lastName"
          :rules="[required, hasNoComma]"
          label="姓"
          name="lastName"
          type="text"
          outlined
          dense
        />
      </v-col>
      <v-col cols="4">
        <v-text-field
          v-model="localUserForm.firstName"
          :rules="[required, hasNoComma]"
          label="名"
          name="firstName"
          type="text"
          outlined
          dense
        />
      </v-col>
      <v-col cols="4">
        <v-text-field
          v-model="localUserForm.middleName"
          :rules="[hasNoComma]"
          label="ミドルネーム"
          name="middleName"
          type="text"
          outlined
          dense
        />
      </v-col>
    </v-row>

    <v-autocomplete
      v-model="localUserForm.departments"
      :items="selectableDepartments"
      label="部署"
      dense
      outlined
      item-text="name"
      item-value="uuid"
      multiple
      return-object
    ></v-autocomplete>

    <v-text-field
      v-model="localUserForm.position"
      :rules="[isPositionName]"
      name="position"
      label="役職"
      type="text"
      outlined
      dense
    />

    <v-text-field
      :value="parsePhone(localUserForm.phone, 'JP')"
      name="phone"
      label="電話番号"
      type="text"
      :rules="[phoneNumber]"
      outlined
      dense
      @input="localUserForm.phone = formatPhoneNumber($event, 'JP')"
    />

    <div class="d-flex align-start">
      <v-tooltip
        top
        :disabled="isFeatureActive(COMPANY_FEATURES.MANAGE_USER_PERMISSION)"
        close-delay="1000"
      >
        <template #activator="tooltipActivator">
          <div
            v-bind="{ ...tooltipActivator.attrs }"
            v-on="{ ...tooltipActivator.on }"
          >
            <v-select
              v-model="localUserForm.roleId"
              class="role-select"
              :items="roleList"
              :rules="[required]"
              name="roleId"
              label="権限"
              outlined
              dense
              :disabled="
                isMe ||
                !isFeatureActive(COMPANY_FEATURES.MANAGE_USER_PERMISSION)
              "
            />
          </div>
        </template>
        <div class="text-pre-line">
          {{ generateInactiveMessage('ユーザー権限管理') }}
        </div>
      </v-tooltip>
      <v-tooltip top>
        <template #activator="{ on, attrs }">
          <span
            class="ml-2 mt-2 permission-detail d-flex align-center"
            v-bind="attrs"
            v-on="on"
          >
            <v-icon class="mr-1" color="primary" dark small>
              mdi-information-outline
            </v-icon>
            選択中の権限詳細を確認
          </span>
        </template>
        <div>
          <div v-if="localUserForm.roleId === RoleId.USER_VIEWER.value">
            <span class="role">{{ RoleId.USER_VIEWER.text }}</span>
            <ul
              v-for="permission in ROLE_PERMISSIONS_DESCRIPTION[
                RoleId.USER_VIEWER.value
              ]"
              :key="permission.feature"
              class="permission"
            >
              <li>
                <div class="feature">{{ permission.feature }}</div>
                <div class="action">{{ permission.actions.join(', ') }}</div>
              </li>
            </ul>
          </div>
          <div
            v-if="
              localUserForm.roleId === RoleId.USER_DOWNLOADABLE_VIEWER.value
            "
          >
            <span class="font-weight-bold">{{
              RoleId.USER_DOWNLOADABLE_VIEWER.text
            }}</span>
            <ul
              v-for="permission in ROLE_PERMISSIONS_DESCRIPTION[
                RoleId.USER_DOWNLOADABLE_VIEWER.value
              ]"
              :key="permission.feature"
              class="permission"
            >
              <li>
                <div class="feature">{{ permission.feature }}</div>
                <div class="action">{{ permission.actions.join(', ') }}</div>
              </li>
            </ul>
          </div>
          <div v-if="localUserForm.roleId === RoleId.USER_EDITOR.value">
            <span class="role">{{ RoleId.USER_EDITOR.text }}</span>
            <ul
              v-for="permission in ROLE_PERMISSIONS_DESCRIPTION[
                RoleId.USER_EDITOR.value
              ]"
              :key="permission.feature"
              class="permission"
            >
              <li>
                <div class="feature">{{ permission.feature }}</div>
                <div class="action">{{ permission.actions.join(', ') }}</div>
              </li>
            </ul>
          </div>
          <div v-if="localUserForm.roleId === RoleId.USER_ADMIN.value">
            <span class="role">{{ RoleId.USER_ADMIN.text }}</span>
            <ul
              v-for="permission in ROLE_PERMISSIONS_DESCRIPTION[
                RoleId.USER_ADMIN.value
              ]"
              :key="permission.feature"
              class="permission"
            >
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
import { ref, watch } from 'vue';
import { CompanyUserFormData } from '@/composables/useUser';
import { Department } from '@/interfaces/model/general/department';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { roleList } from '@/lib/formItem';
import { RoleId } from '@/lib/enum';
import { usePermissionComposable } from '@/composables/usePermission';
import { required, phoneNumber, isPositionName, hasNoComma } from '@/lib/rule';
import { VForm } from 'vuetify/lib/components';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';

const props = defineProps<{
  isEdit?: boolean;
  isMe?: boolean;
  userForm: CompanyUserFormData;
  selectableDepartments: Department[];
}>();
const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:userForm', data: CompanyUserFormData): void;
}>();

const { isFeatureActive, COMPANY_FEATURES, generateInactiveMessage } =
  useCompanyFeatureComposable();
const { ROLE_PERMISSIONS_DESCRIPTION } = usePermissionComposable();

const form = ref<InstanceType<typeof VForm> | null>(null);
const isValidForm = ref<boolean>(false);
const localUserForm = ref<CompanyUserFormData>({ ...props.userForm });

const validate = () => {
  form.value?.validate();
};
const resetValidation = () => {
  form.value?.resetValidation();
};
const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

watch(
  () => props.userForm,
  (newVal) => {
    localUserForm.value = { ...newVal };
  },
  { deep: true }
);

watch(
  localUserForm,
  (newVal) => {
    emits('update:userForm', { ...newVal });
  },
  { deep: true }
);

defineExpose({
  validate,
  resetValidation,
});
</script>

<style lang="scss">
.role-select {
  max-width: 200px;
}
.permission-detail {
  font-size: 14px;
}

.role {
  font-weight: bold;
}
.permission {
  margin-left: 8px;
  margin-bottom: 4px;

  .feature {
    font-weight: bold;
  }

  .action {
    font-size: 0.8rem;
    margin-left: 8px;
  }
}
</style>
