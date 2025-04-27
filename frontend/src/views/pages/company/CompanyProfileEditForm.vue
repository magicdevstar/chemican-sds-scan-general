<template>
  <div class="pa-12">
    <div class="font-weight-bold company-profile-title pb-8">
        {{ $t(m.companyProfile) }}
    </div>
    <v-form ref="form" :value="isValidForm" @input="updateIsValidForm">
      <v-text-field
        :disabled="disabled"
        :value="name"
        :rules="[required]"
        outlined
        name="name"
        :label="$t(sharedMessages.companyName)"
        type="text"
        @input="updateName"
      />

      <v-text-field
        :disabled="disabled"
        :value="parsePhone(phone, 'JP')"
        name="phone"
        outlined
        :label="$t(m.contactNumber)"
        type="text"
        :rules="[phoneNumber]"
        @input="updatePhone(formatPhoneNumber($event, 'JP'))"
      />
    </v-form>
  </div>
</template>

<script setup lang="ts">
import { defineMessages } from '@/lib/i18n';

import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { phoneNumber, required } from '@/lib/rule';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  contactNumber: '連絡先',
  companyProfile: '会社情報'
});

const props = defineProps<{
  name: string;
  phone: string;
  planId: number;
  disabled?: boolean;
  isValidForm: boolean;
}>();

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:name', data: string): void;
  (e: 'update:phone', data: string): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateName = (e: string) => {
  emits('update:name', e);
};

const updatePhone = (e: string) => {
  emits('update:phone', e);
};
</script>

<style lang="scss" scoped>
.company-profile-title {
  font-size: 1rem !important;
}
</style>