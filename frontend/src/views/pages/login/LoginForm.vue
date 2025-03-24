<template>
  <v-form v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">{{ $t(sharedMessages.email) }}</p>
    <v-text-field
      :rules="[required]"
      name="login"
      type="text"
      data-cy="email-input"
      outlined
      dense
      autofocus
      @input="updateEmail"
    />
    <p class="mb-0">{{ $t(sharedMessages.password) }}</p>
    <v-text-field
      id="password"
      :rules="[required, isRightLengthPasswordForLogin]"
      name="password"
      data-cy="password-input"
      :append-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
      :type="showPassword ? 'text' : 'password'"
      :hint="$t(sharedMessages.passwordFormatInfoLogin)"
      outlined
      dense
      @keydown.enter="submit"
      @input="updatePassword"
      @click:append="showPassword = !showPassword"
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import { isRightLengthPasswordForLogin, required } from '@/lib/rule';
import sharedMessages from '@/lib/shared-messages';

defineProps<{
  email: string;
  password: string;
}>();

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:email', data: string): void;
  (e: 'update:password', data: string): void;
  (e: 'submit'): void;
}>();

const isValidForm = ref<boolean>(false);
const showPassword = ref(false);

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateEmail = (e: string) => {
  emits('update:email', e);
};

const updatePassword = (e: string) => {
  emits('update:password', e);
};

const submit = () => {
  emits('submit');
};
</script>

<style></style>
