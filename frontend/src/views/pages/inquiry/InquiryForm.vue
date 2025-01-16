<template>
  <v-form ref="formRef" :value="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">{{ $t(sharedMessages.email) }}</p>
    <v-text-field
      :value="email"
      :rules="[required, isRightEmailAddress, isNotFreeEmailDomain]"
      name="email"
      type="text"
      outlined
      dense
      @input="updateEmail"
    />

    <p class="mb-0">{{ $t(sharedMessages.fullName) }}</p>
    <v-row>
      <v-col cols="4">
        <v-text-field
          :value="lastName"
          :rules="[required, hasNoComma]"
          :label="$t(sharedMessages.lastName)"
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
          :rules="[required, hasNoComma]"
          :label="$t(sharedMessages.firstName)"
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
          :rules="[hasNoComma]"
          :label="$t(sharedMessages.middleName)"
          name="middleName"
          type="text"
          outlined
          dense
          @input="updateMiddleName"
        />
      </v-col>
    </v-row>

    <p class="mb-0">{{ $t(sharedMessages.companyName) }}</p>
    <v-text-field
      :value="companyName"
      :rules="[required, isCompanyName, isMeaningfulCompanyName]"
      name="companyName"
      type="text"
      outlined
      dense
      @input="updateCompanyName"
    />

    <p class="mb-0">{{ $t(m.department) }}</p>
    <v-text-field
      :value="department"
      :rules="[required, isDepartmentName, hasNoComma]"
      name="department"
      type="text"
      outlined
      dense
      @input="updateDepartment"
    />

    <p class="mb-0">{{ $t(sharedMessages.positionOrTitle) }}</p>
    <v-text-field
      :value="position"
      :rules="[required, isPositionName]"
      name="position"
      type="text"
      outlined
      dense
      @input="updatePosition"
    />

    <p class="mb-0">{{ $t(sharedMessages.contactPhoneNumber) }}</p>
    <v-text-field
      :value="parsePhone(phone, 'JP')"
      name="phone"
      type="text"
      :rules="[required, phoneNumber]"
      outlined
      dense
      @input="updatePhone(formatPhoneNumber($event, 'JP'))"
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

import {
  required,
  phoneNumber,
  isCompanyName,
  isMeaningfulCompanyName,
  isDepartmentName,
  isPositionName,
  isRightEmailAddress,
  isNotFreeEmailDomain,
  hasNoComma,
} from '@/lib/rule';

defineProps<{
  isValidForm: boolean;
  email: string;
  phone: string;
  department: string;
  position: string;
  firstName: string;
  lastName: string;
  middleName: string;
  companyName: string;
}>();

const m = defineMessages({
  department: '部署名（部署がない場合は「なし」と記載ください）',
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
