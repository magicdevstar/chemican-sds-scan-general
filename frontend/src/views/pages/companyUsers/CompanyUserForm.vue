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
      :label="$t(sharedMessages.email)"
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
          :label="$t(sharedMessages.lastName)"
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
          :label="$t(sharedMessages.firstName)"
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
          :label="$t(sharedMessages.middleName)"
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
      :label="$t(sharedMessages.department)"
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
      :label="$t(sharedMessages.position)"
      type="text"
      outlined
      dense
    />

    <v-text-field
      :value="parsePhone(localUserForm.phone, 'JP')"
      name="phone"
      :label="$t(sharedMessages.phoneNumber)"
      type="text"
      :rules="[phoneNumber]"
      outlined
      dense
      @input="localUserForm.phone = formatPhoneNumber($event, 'JP')"
    />

    <v-text>{{ $t(sharedMessages.newsletterPreference) }}</v-text>
    <v-radio-group v-model="localUserForm.isSubscribe" row class="ma-0">
      <v-radio :label="$t(sharedMessages.subscribe)" :value="true" />
      <v-radio :label="$t(sharedMessages.unsubscribe)" :value="false" />
    </v-radio-group>

    <div class="d-flex align-start">
      <v-tooltip
        top
        :disabled="isFeatureActive(COMPANY_FEATURES.MANAGE_USER_PERMISSION)"
        close-delay="1000"
      >
        <template #activator="tooltipActivator">
          <div
            class="flex-grow-1"
            v-bind="{ ...tooltipActivator.attrs }"
            v-on="{ ...tooltipActivator.on }"
          >
            <v-select
              v-model="localUserForm.roleId"
              :items="getRoleList()"
              :rules="[required]"
              name="roleId"
              :label="$t(sharedMessages.role)"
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
          {{ generateInactiveMessage($t(m.userRoleManagement)) }}
        </div>
      </v-tooltip>
      <v-tooltip top>
        <template #activator="{ on, attrs }">
          <span
            class="ml-2 mt-2 permission-detail d-flex align-center flex-shrink-0"
            v-bind="attrs"
            v-on="on"
          >
            <v-icon class="mr-1" color="primary" dark small>
              mdi-information-outline
            </v-icon>
            {{ $t(m.checkSelectedRoleDetails) }}
          </span>
        </template>
        <div>
          <div v-if="localUserForm.roleId === RoleId.USER_VIEWER.value">
            <span class="role">{{ $t(RoleId.USER_VIEWER.messageId) }}</span>
            <ul
              v-for="permission in ROLE_PERMISSIONS_DESCRIPTION[
                RoleId.USER_VIEWER.value
              ]"
              :key="permission.feature"
              class="permission"
            >
              <li>
                <div class="feature">{{ $t(permission.feature) }}</div>
                <div class="action">
                  {{ permission.actions.map((m) => $t(m)).join(', ') }}
                </div>
              </li>
            </ul>
          </div>
          <div
            v-if="
              localUserForm.roleId === RoleId.USER_DOWNLOADABLE_VIEWER.value
            "
          >
            <span class="role">{{
              $t(RoleId.USER_DOWNLOADABLE_VIEWER.messageId)
            }}</span>
            <ul
              v-for="permission in ROLE_PERMISSIONS_DESCRIPTION[
                RoleId.USER_DOWNLOADABLE_VIEWER.value
              ]"
              :key="permission.feature"
              class="permission"
            >
              <li>
                <div class="feature">{{ $t(permission.feature) }}</div>
                <div class="action">
                  {{ permission.actions.map((m) => $t(m)).join(', ') }}
                </div>
              </li>
            </ul>
          </div>
          <div v-if="localUserForm.roleId === RoleId.USER_EDITOR.value">
            <span class="role">{{ $t(RoleId.USER_EDITOR.messageId) }}</span>
            <ul
              v-for="permission in ROLE_PERMISSIONS_DESCRIPTION[
                RoleId.USER_EDITOR.value
              ]"
              :key="permission.feature"
              class="permission"
            >
              <li>
                <div class="feature">{{ $t(permission.feature) }}</div>
                <div class="action">
                  {{ permission.actions.map((m) => $t(m)).join(', ') }}
                </div>
              </li>
            </ul>
          </div>
          <div v-if="localUserForm.roleId === RoleId.USER_ADMIN.value">
            <span class="role">{{ $t(RoleId.USER_ADMIN.messageId) }}</span>
            <ul
              v-for="permission in ROLE_PERMISSIONS_DESCRIPTION[
                RoleId.USER_ADMIN.value
              ]"
              :key="permission.feature"
              class="permission"
            >
              <li>
                <div class="feature">{{ $t(permission.feature) }}</div>
                <div class="action">
                  {{ permission.actions.map((m) => $t(m)).join(', ') }}
                </div>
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
import { getRoleList } from '@/lib/formItem';
import { RoleId } from '@/lib/enum';
import { usePermissionComposable } from '@/composables/usePermission';
import { required, phoneNumber, isPositionName, hasNoComma } from '@/lib/rule';
import { VForm } from 'vuetify/lib/components';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  checkSelectedRoleDetails: '選択中の権限詳細を確認',
  userRoleManagement: 'ユーザー権限管理',
});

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
