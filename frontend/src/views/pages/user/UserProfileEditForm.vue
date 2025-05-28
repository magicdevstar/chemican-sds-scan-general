<template>
  <v-form
    ref="form"
    v-model="isValidForm"
    lazy-validation
    @input="updateIsValidForm"
  >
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

    <v-text-field
      :value="email"
      :rules="[required]"
      name="email"
      :label="$t(sharedMessages.email)"
      type="text"
      outlined
      dense
      disabled
      :hint="$t(m.changeEmailSupport)"
      persistent-hint
    />

    <v-autocomplete
      :items="selectableDepartments"
      :value="departments"
      :label="$t(sharedMessages.departments)"
      dense
      outlined
      item-text="name"
      item-value="uuid"
      multiple
      return-object
      @input="updateDepartments"
    ></v-autocomplete>

    <v-text-field
      :value="position"
      :rules="[isPositionName]"
      name="position"
      :label="$t(sharedMessages.position)"
      type="text"
      outlined
      dense
      @input="updatePosition"
    />

    <v-text-field
      :value="parsePhone(phone, 'JP')"
      name="phone"
      :label="$t(sharedMessages.phoneNumber)"
      type="text"
      :rules="[phoneNumber]"
      outlined
      dense
      @input="updatePhone(formatPhoneNumber($event, 'JP'))"
    />

    <p class="mb-1 text-caption">
      {{ $t(sharedMessages.newsletterPreference) }}
    </p>
    <v-radio-group
      class="mt-0 mb-2"
      row
      :value="isSubscribe ? 'subscribe' : 'unsubscribe'"
      @change="updateIsSubscribe"
    >
      <v-radio
        :label="$t(sharedMessages.subscribe)"
        value="subscribe"
      ></v-radio>
      <v-radio
        :label="$t(sharedMessages.unsubscribe)"
        value="unsubscribe"
      ></v-radio>
    </v-radio-group>

    <v-text-field
      :value="$t(RoleId.fromRoleId(role.id).messageId)"
      name="role"
      :label="$t(sharedMessages.role)"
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
import { defineMessages } from '@/lib/i18n';
import { Department } from '@/interfaces/model/general/department';
import { Role } from '@/interfaces/api/general/user';
import { RoleId } from '@/lib/enum';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { required, phoneNumber, isPositionName, hasNoComma } from '@/lib/rule';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  changeEmailSupport: 'メールアドレスの変更はサポートにお問い合わせください',
});

defineProps<{
  firstName: string;
  lastName: string;
  middleName: string;
  email: string;
  phone: string;
  isSubscribe: boolean;
  departments: Department[];
  position: string;
  role: Role;
  selectableDepartments: Department[];
}>();

const isValidForm = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:firstName', data: string): void;
  (e: 'update:lastName', data: string): void;
  (e: 'update:middleName', data: string): void;
  (e: 'update:phone', data: string): void;
  (e: 'update:isSubscribe', data: boolean): void;
  (e: 'update:departments', data: Department[]): void;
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

const updatePhone = (e: string) => {
  emits('update:phone', e);
};

const updateIsSubscribe = (e: string) => {
  emits('update:isSubscribe', e === 'subscribe');
};

const updateDepartments = (e: Department[]) => {
  emits('update:departments', e);
};

const updatePosition = (e: string) => {
  emits('update:position', e);
};
</script>

<style></style>
