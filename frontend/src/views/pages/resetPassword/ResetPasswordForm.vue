<template>
  <v-form ref="form" v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">{{ $t(sharedMessages.password) }}</p>
    <v-text-field
      id="password"
      name="password"
      :type="showPassword ? 'text' : 'password'"
      :value="password"
      :append-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
      :error-messages="errors.first('password')"
      :rules="[required, isRightLengthPassword]"
      :hint="$t(sharedMessages.passwordFormatInfo)"
      outlined
      dense
      @input="updatePassword"
      @click:append="showPassword = !showPassword"
    />
    <p class="mb-0">{{ $t(sharedMessages.passwordConfirmation) }}</p>
    <v-text-field
      id="passwordComfirmation"
      :type="showPasswordConfirmation ? 'text' : 'password'"
      name="passwordComfirmation"
      :append-icon="showPasswordConfirmation ? 'mdi-eye' : 'mdi-eye-off'"
      :value="passwordComfirmation"
      :rules="[
        isConfirmed(
          password,
          passwordComfirmation,
          $t(sharedMessages.passwordMismatch)
        ),
      ]"
      :hint="$t(sharedMessages.passwordFormatInfo)"
      outlined
      dense
      @click:append="showPasswordConfirmation = !showPasswordConfirmation"
      @input="updatePasswordComfirmation"
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { isConfirmed, isRightLengthPassword, required } from '@/lib/rule';
import sharedMessages from '@/lib/shared-messages';

defineProps<{
  password: string;
  passwordComfirmation: string;
}>();

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:password', data: string): void;
  (e: 'update:passwordComfirmation', data: string): void;
}>();

const isValidForm = ref<boolean>(false);
const showPassword = ref<boolean>(false);
const showPasswordConfirmation = ref<boolean>(false);

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updatePassword = (e: string) => {
  emits('update:password', e);
};

const updatePasswordComfirmation = (e: string) => {
  emits('update:passwordComfirmation', e);
};
</script>

<style></style>
