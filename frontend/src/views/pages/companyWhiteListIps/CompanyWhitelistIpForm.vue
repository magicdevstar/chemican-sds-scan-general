<template>
  <v-form v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0 text-right primary--text">
      {{ $t(m.currentIpAddress) }}: {{ clientIp }}
    </p>
    <v-text-field
      :value="ipAddress"
      :rules="[required, isIpAddress]"
      name="ipAddress"
      :label="$t(m.ipAddress)"
      type="text"
      outlined
      dense
      @input="updateIpAddress"
    />

    <v-text-field
      :value="name"
      name="name"
      :label="$t(sharedMessages.nameForManagement)"
      type="text"
      outlined
      dense
      @input="updateName"
    />
  </v-form>
</template>

<script setup lang="ts">
import { isIpAddress, required } from '@/lib/rule';
import { ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  currentIpAddress: '現在のIPアドレス',
  ipAddress: 'IPアドレス',
});

export interface CompanyWhitelistIpFormData {
  ipAddress: string;
  name: string;
  clientIp: string;
}

defineProps<{
  ipAddress: string;
  name: string;
  clientIp?: string;
}>();

const isValidForm = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:ipAddress', data: string): void;
  (e: 'update:name', data: string): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateIpAddress = (e: string) => {
  emits('update:ipAddress', e);
};

const updateName = (e: string) => {
  emits('update:name', e);
};
</script>

<style></style>
