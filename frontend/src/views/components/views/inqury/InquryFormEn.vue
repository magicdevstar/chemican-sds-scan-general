<template>
  <v-form ref="formRef" :value="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">Email</p>
    <v-text-field
      :value="email"
      :rules="[requiredEn]"
      name="email"
      type="text"
      outlined
      dense
      @input="updateEmail"
    />

    <p class="mb-0">Name</p>
    <v-row>
      <v-col cols="4">
        <v-text-field
          :value="lastName"
          :rules="[requiredEn]"
          label="Last Name"
          name="lastName"
          type="text"
          outlined
          dense
          @input="updateLastName"
        />
      </v-col>
      <v-col cols="4">
        <v-text-field
          :value="firstName"
          :rules="[requiredEn]"
          label="First Name"
          name="firstName"
          type="text"
          outlined
          dense
          @input="updateFirstName"
        />
      </v-col>
      <v-col cols="4">
        <v-text-field
          :value="middleName"
          label="Middle Name"
          name="middleName"
          type="text"
          outlined
          dense
          @input="updateMiddleName"
        />
      </v-col>
    </v-row>

    <p class="mb-0">Company Name</p>
    <v-text-field
      :value="companyName"
      :rules="[requiredEn, isCompanyNameEn]"
      name="companyName"
      type="text"
      outlined
      dense
      @input="updateCompanyName"
    />

    <p class="mb-0">
      Department (If you do not have a department, please write "none")
    </p>
    <v-text-field
      :value="department"
      :rules="[requiredEn, isDepartmentNameEn]"
      name="department"
      type="text"
      outlined
      dense
      @input="updateDepartment"
    />

    <p class="mb-0">
      Position or Title (If you do not have a position, please indicate "none")
    </p>
    <v-text-field
      :value="position"
      :rules="[requiredEn, isPositionNameEn]"
      name="position"
      type="text"
      outlined
      dense
      @input="updatePosition"
    />

    <p class="mb-0">Phone</p>
    <v-text-field
      :value="parsePhone(phone, 'JP')"
      name="phone"
      type="text"
      :rules="[requiredEn, phoneNumberEn]"
      outlined
      dense
      @input="updatePhone(formatPhoneNumber($event, 'JP'))"
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';

import {
  phoneNumberEn,
  requiredEn,
  isCompanyNameEn,
  isDepartmentNameEn,
  isPositionNameEn,
} from '@/lib/rule';

defineProps({
  isValidForm: {
    type: Boolean,
    required: true,
  },
  email: {
    type: String,
    required: true,
  },
  phone: {
    type: String,
    required: true,
  },
  department: {
    type: String,
    required: true,
  },
  position: {
    type: String,
    required: true,
  },
  firstName: {
    type: String,
    required: true,
  },
  lastName: {
    type: String,
    required: true,
  },
  middleName: {
    type: String,
    required: true,
  },
  companyName: {
    type: String,
    required: true,
  },
});

const formRef = ref(null);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:firstName', data: string): void;
  (e: 'update:lastName', data: string): void;
  (e: 'update:middleName', data: string): void;
  (e: 'update:companyName', data: string): void;
  (e: 'update:email', data: string): void;
  (e: 'update:phone', data: string): void;
  (e: 'update:department', data: string): void;
  (e: 'update:position', data: string): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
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

const updateCompanyName = (e: string) => {
  emits('update:companyName', e);
};

const updateEmail = (e: string) => {
  emits('update:email', e);
};

const updatePhone = (e: string) => {
  emits('update:phone', e);
};

const updateDepartment = (e: string) => {
  emits('update:department', e);
};

const updatePosition = (e: string) => {
  emits('update:position', e);
};

onMounted(() => {
  if (formRef.value) {
    formRef.value.validate();
  }
});
</script>

<style></style>
