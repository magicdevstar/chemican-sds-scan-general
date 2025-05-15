<template>
  <v-dialog v-model="visible" width="680">
    <v-card style="color: #000 !important">
      <v-card-title class="text-h5 lighten-2 title">
        {{ $t(m.enterPasswordToProceed) }}
      </v-card-title>

      <div class="form-wrapper">
        <v-card-text>
          <v-form v-model="isValidForm" @input="updateIsValidForm">
            <p class="mb-0">{{ $t(sharedMessages.password) }}</p>
            <v-text-field
              id="password"
              :rules="[required]"
              name="password"
              data-cy="password-input"
              :append-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
              :type="showPassword ? 'text' : 'password'"
              outlined
              dense
              autofocus
              @keydown.enter="handleConfirmAction"
              @input="updatePassword"
              @click:append="showPassword = !showPassword"
            />
          </v-form>
        </v-card-text>
      </div>

      <v-divider></v-divider>

      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn
          class="font-weight-bold"
          color="cancel"
          text
          @click="handleCancelAction"
        >
          {{ $t(sharedMessages.cancel) }}
        </v-btn>
        <v-btn
          color="primary"
          class="font-weight-bold"
          text
          :disabled="!isValidForm"
          @click="handleConfirmAction"
        >
          {{ $t(m.confirm) }}
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue';
import { required } from '@/lib/rule';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  enterPasswordToProceed: 'パスワードを入力して続行してください',
  confirm: '確認',
});

const isValidForm = ref<boolean>(false);
const password = ref<string>('');
const showPassword = ref(false);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'submit'): void;
  (e: 'cancel'): void;
}>();

const props = defineProps({
  isOpen: {
    type: Boolean,
    required: true,
  },
});

const updatePassword = (e: string) => {
  password.value = e;
};

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const handleConfirmAction = (e) => {
  e.preventDefault();
  emits('submit', password.value);
};

const handleCancelAction = () => {
  emits('cancel');
};

const visible = computed(() => props.isOpen);
</script>

<style lang="scss" scoped>
.title {
  background-color: #e9e9e9;
  color: #3d7a64;
  font-weight: 700 !important;
}

.form-wrapper {
  padding: 16px;
}
</style>
