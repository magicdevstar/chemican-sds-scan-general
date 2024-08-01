<template>
  <v-form v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0 text-right primary--text">
      現在のIPアドレス: {{ clientIp }}
    </p>
    <p class="mb-0">IPアドレス</p>
    <v-text-field
      :value="ipAddress"
      :rules="[required, isIpAddress]"
      name="ipAddress"
      label="IPアドレス"
      type="text"
      outlined
      dense
      @input="updateIpAddress"
    />

    <p class="mb-0">名前(管理用)</p>
    <v-text-field
      :value="name"
      name="name"
      label="名前"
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

export interface CompanyWhitelistIpFormData {
  ipAddress: string;
  name: string;
  clientIp: string;
}

defineProps({
  ipAddress: {
    type: String,
    required: true,
  },
  name: {
    type: String,
    default: '',
  },
  clientIp: {
    type: String,
    default: '',
  },
});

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
