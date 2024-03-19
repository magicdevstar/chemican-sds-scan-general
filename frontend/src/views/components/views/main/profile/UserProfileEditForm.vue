<template>
  <v-form
    v-model="isValidForm"
    ref="form"
    lazy-validation
    @input="updateIsValidForm"
  >
    <v-row>
      <v-col cols="4">
        <v-text-field
          :value="lastName"
          @input="updateLastName"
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
          :value="firstName"
          @input="updateFirstName"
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
          :value="middleName"
          @input="updateMiddleName"
          label="ミドルネーム"
          name="middleName"
          type="text"
          outlined
          dense
        />
      </v-col>
    </v-row>

    <v-text-field
      :value="email"
      @input="updateEmail"
      :rules="[required]"
      name="email"
      label="メールアドレス"
      type="text"
      outlined
      dense
    />

    <v-autocomplete
      :items="selectableDepartments"
      :value="departments"
      @input="updateDepartments"
      label="部署"
      dense
      outlined
      item-text="name"
      item-value="uuid"
      multiple
      return-object
    ></v-autocomplete>

    <v-text-field
      :value="position"
      @input="updatePosition"
      :rules="[required, isPositionName]"
      name="position"
      label="役職"
      type="text"
      outlined
      dense
    />

    <v-text-field
      :value="parsePhone(phone, 'JP')"
      @input="updatePhone(formatPhoneNumber($event, 'JP'))"
      name="phone"
      label="電話番号"
      type="text"
      :rules="[phoneNumber]"
      outlined
      dense
    />

    <v-text-field
      :value="RoleId.fromRoleId(role.id).text"
      name="role"
      label="権限"
      type="text"
      outlined
      dense
      disabled
      readonly
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { Department } from '@/interfaces/model/general/department';
import { Role } from '@/interfaces/api/general/user';
import { RoleId } from '@/lib/enum';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import {
  required,
  phoneNumber,
  isCompanyName,
  isPositionName,
} from '@/lib/rule';

const props = defineProps<{
  firstName: string;
  lastName: string;
  middleName: string;
  email: string;
  phone: string;
  departments: Department[];
  position: string;
  role: Role;
  selectableDepartments: Department[];
}>();

const isValidForm = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:email', data: string): void;
  (e: 'update:firstName', data: string): void;
  (e: 'update:lastName', data: string): void;
  (e: 'update:middleName', data: string): void;
  (e: 'update:phone', data: string): void;
  (e: 'update:departments', data: Department[]): void;
  (e: 'update:position', data: string): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateEmail = (e: string) => {
  emits('update:email', e);
};

const updateFirstName = (e: string) => {
  emits('update:firstName', e);
};

const updateLastName = (e: string) => {
  emits('update:lastName', e);
};

const updateMiddleName = (e: string) => {
  emits('update:middleName', e);
};

const updatePhone = (e: string) => {
  emits('update:phone', e);
};

const updateDepartments = (e: Department[]) => {
  emits('update:departments', e);
};

const updatePosition = (e: string) => {
  emits('update:position', e);
};
</script>

<style></style>
