<template>
  <v-dialog
      v-model="localValue"
      width="500"
      :retain-focus="false"
      :persistent="isLoading"
      @click:outside="closeDialog"
      @keydown.esc="closeDialog"
  >
    <BaseFormCard header="パスワードの再発行">
      <template #content>
        <v-card-text class="mt-6">
          <v-form ref="formRef" v-model="isValidForm">
            <v-text-field
                v-model="email"
                label="メールアドレス"
                readonly
                outlined
                dense
            />
          </v-form>
        </v-card-text>
      </template>

      <template #action>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn
              color="cancel"
              text
              :loading="isLoading"
              @click="handleCancelClick"
          >
            キャンセル
          </v-btn>
          <v-btn
              color="primary"
              text
              :loading="isLoading"
              @click="handleResetClick"
          >
            パスワードを再発行
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { useUserComposable } from '@/composables/useUser';

const { resetCompanyUserPassword } = useUserComposable();

const props = defineProps<{
  value: boolean;
  userId: string;
  userEmail: string;
}>();

const emits = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'reset', userId: string): void;
}>();

const localValue = ref(props.value);
const email = ref(props.userEmail);
const isValidForm = ref(false);
const isLoading = ref(false);
const formRef = ref();

const closeDialog = () => {
  if (isLoading.value) {
    return;
  }
  formRef.value?.resetValidation();
  localValue.value = false;
  emits('input', false);
};

const handleResetClick = async () => {
  try {
    isLoading.value = true;
    await resetCompanyUserPassword(props.userId);
    console.log('Password reset successfully for user ID:', props.userId);
    emits('reset', props.userId);
    isLoading.value = false;
    closeDialog();
  } catch (e) {
    console.error('Failed to reset password:', e);
    isLoading.value = false;
  }
};

const handleCancelClick = () => {
  closeDialog();
};

watch(
    () => props.value,
    (newValue) => {
      localValue.value = newValue;
    }
);

watch(
    () => props.userEmail,
    (newValue) => {
      email.value = newValue;
    }
);
</script>

<style scoped lang="scss"></style>
