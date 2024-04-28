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
      readonly
      disabled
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

    <div class="role-select">
      <v-select
        v-model="userForm.roleId"
        :items="roleList"
        :rules="[required]"
        name="roleId"
        label="権限"
        outlined
        dense
      />
    </div>
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { CompanyUserFormData } from '@/views/composables/main/general/useUser';
import { Department } from '@/interfaces/model/general/department';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { roleList } from '@/lib/formItem';
import {
  required,
  phoneNumber,
  isPositionName,
} from '@/lib/rule';

defineProps<{
  userForm: CompanyUserFormData;
  selectableDepartments: Department[];
}>();
const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
}>();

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

<style></style>
