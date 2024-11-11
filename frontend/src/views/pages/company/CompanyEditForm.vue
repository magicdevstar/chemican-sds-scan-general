<template>
  <v-form ref="form" :value="isValidForm" @input="updateIsValidForm">
    <v-text-field
      :disabled="disabled"
      :value="name"
      :rules="[required]"
      prepend-icon="domain"
      name="name"
      :label="$t(sharedMessages.companyName)"
      type="text"
      @input="updateName"
    />

    <v-text-field
      :disabled="disabled"
      :value="parsePhone(phone, 'JP')"
      prepend-icon="call"
      name="phone"
      :label="$t(m.contactNumber)"
      type="text"
      :rules="[phoneNumber]"
      @input="updatePhone(formatPhoneNumber($event, 'JP'))"
    />

    <v-text-field
      v-if="planId > PlanId.FREE.value"
      :value="formatSubscribedAt"
      :label="$t(m.subscriptionDate)"
      prepend-inner-icon="mdi-calendar"
      disabled
    />

    <v-text-field
      v-if="planId > PlanId.FREE.value"
      :value="formatRenewedAt"
      :label="$t(m.renewalDate)"
      prepend-inner-icon="mdi-calendar"
      disabled
    />
  </v-form>
</template>

<script setup lang="ts">
import { formatToDateTime } from '@/utils/datetime';
import { computed } from 'vue';
import { defineMessages } from '@/lib/i18n';

import { PlanId } from '@/lib/enum';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { phoneNumber, required } from '@/lib/rule';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  contactNumber: '連絡先',
  subscriptionDate: '契約日',
  renewalDate: '契約更新日',
});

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
  return formatToDateTime(props.renewedAt, {
    format: 'yyyy年MM月dd日 HH:mm',
  });
});

const formatSubscribedAt = computed((): string => {
  return formatToDateTime(props.subscribedAt, {
    format: 'yyyy年MM月dd日 HH:mm',
  });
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
