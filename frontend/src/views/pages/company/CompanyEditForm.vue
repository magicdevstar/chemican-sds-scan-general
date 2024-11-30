<template>
  <v-form ref="form" :value="isValidForm" @input="updateIsValidForm">
    <v-text-field
      :disabled="disabled"
      :value="name"
      :rules="[required]"
      prepend-icon="domain"
      name="name"
      label="企業名"
      type="text"
      @input="updateName"
    />

    <v-text-field
      :disabled="disabled"
      :value="parsePhone(phone, 'JP')"
      prepend-icon="call"
      name="phone"
      label="連絡先"
      type="text"
      :rules="[phoneNumber]"
      @input="updatePhone(formatPhoneNumber($event, 'JP'))"
    />

    <v-text-field
      v-if="planId > PlanId.FREE.value"
      :value="formatSubscribedAt"
      label="契約日"
      prepend-inner-icon="mdi-calendar"
      disabled
    />

    <v-text-field
      v-if="planId > PlanId.FREE.value"
      :value="formatRenewedAt"
      label="契約更新日"
      prepend-inner-icon="mdi-calendar"
      disabled
    />
  </v-form>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { computed } from 'vue';

import { PlanId } from '@/lib/enum';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { phoneNumber, required } from '@/lib/rule';

const props = defineProps<{
  name: string;
  phone: string;
  planId: number;
  disabled?: boolean;
  isValidForm: boolean;
  subscribedAt?: string;
  renewedAt?: string;
}>();

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:name', data: string): void;
  (e: 'update:phone', data: string): void;
}>();

const formatRenewedAt = computed((): string => {
  return props.renewedAt
    ? DateTime.fromISO(props.renewedAt).toFormat('yyyy年MM月dd日 HH:mm')
    : '';
});

const formatSubscribedAt = computed((): string => {
  return props.subscribedAt
    ? DateTime.fromISO(props.subscribedAt).toFormat('yyyy年MM月dd日 HH:mm')
    : '';
});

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
