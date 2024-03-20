<template>
  <v-form ref="form" v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">メールアドレス</p>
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

    <p class="mb-0">部署</p>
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

    <p class="mb-0">役職</p>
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

    <p class="mb-0">電話番号</p>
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

    <div class="role-select">
      <v-select
        v-model="roleId"
        @input="updateRoleId"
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
import { ref, onMounted } from 'vue';
import { Department } from '@/interfaces/model/general/department';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { roleList } from '@/lib/formItem';
import {
  required,
  phoneNumber,
  isCompanyName,
  isPositionName,
} from '@/lib/rule';

defineProps<{
  firstName: string;
  lastName: string;
  middleName: string;
  email: string;
  phone: string;
  departments: Department[];
  position: string;
  roleId: number;
  selectableDepartments: Department[];
}>();

const isValidForm = ref<boolean>(false);
const form = ref<any | null>(null);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:email', data: string): void;
  (e: 'update:firstName', data: string): void;
  (e: 'update:lastName', data: string): void;
  (e: 'update:middleName', data: string): void;
  (e: 'update:phone', data: string): void;
  (e: 'update:department', data: string): void;
  (e: 'update:departments', data: string): void;
  (e: 'update:position', data: string): void;
  (e: 'update:roleId', data: number): void;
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
const updateDepartments = (e: string) => {
  emits('update:departments', e);
};
const updatePosition = (e: string) => {
  emits('update:position', e);
};
const updateRoleId = (e: number) => {
  emits('update:roleId', e);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>

<style></style>
