<template>
  <v-dialog
    v-model="localValue"
    width="500"
    :retain-focus="false"
    :persistent="isLoading"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <BaseFormCard :header="$t(m.modalTitle)">
      <template #content>
        <v-card-text class="mt-2">
          <div class="mb-4">{{ $t(m.modalDescription) }}</div>
          <div>
            <p class="form-label mb-2">{{ $t(m.formLabel) }}</p>
            <v-form ref="formRef" v-model="isValidForm">
              <v-textarea
                v-model="name"
                auto-grow
                outlined
                rows="2"
                row-height="32"
                persistent-hint
                :hint="$t(m.hint)"
                :rules="[required, noLineBreak, isValidLength(48)]"
                @change="sanitize"
              ></v-textarea>
            </v-form>
          </div>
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
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-btn
            color="primary"
            text
            :loading="isLoading"
            @click="handleSaveClick"
          >
            {{ $t(sharedMessages.save) }}
          </v-btn>
        </v-card-actions>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>
<script setup lang="ts">
import { isValidLength, noLineBreak, required } from '@/lib/rule';
import store from '@/store';
import { dispatchCreateUserSearchCriteria } from '@/store/main/actionsMain';
import {
  readAssertedCompanyId,
  readAssertedUserProfile,
} from '@/store/main/getters';
import { ref, watch } from 'vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { SDS_FILTER_LOCAL_STORAGE_KEY } from '@/composables/useSdsFilter';
import { UserSearchCriteria } from '@/interfaces/api/general/company';

const m = defineMessages({
  modalTitle: '現在のフィルター条件に名前をつけて保存する',
  modalDescription:
    'フィルター条件を保存することで、ワンクリックで適用することができるようになります。',
  formLabel: 'フィルター条件名（必須）',
  hint: '48文字以内',
});

const props = defineProps<{
  value: boolean;
}>();
const emits = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'created', value: UserSearchCriteria): void;
}>();

const localValue = ref(props.value);

watch(
  () => props.value,
  (newValue) => {
    localValue.value = newValue;
  }
);

const isValidForm = ref(false);
const isLoading = ref(false);
const formRef = ref();
const name = ref('');

const closeDialog = () => {
  if (isLoading.value) {
    return;
  }

  formRef.value?.reset();
  localValue.value = false;
  emits('input', false);
};

const sanitize = (value: string) => {
  // Remove line breaks and spaces
  name.value = value.replace(/\r?\n/g, '').replace(/\s/g, '');
};

const handleSaveClick = async () => {
  formRef.value?.validate();
  if (!isValidForm.value) {
    return;
  }
  isLoading.value = true;
  try {
    const criteria = JSON.parse(
      localStorage.getItem(SDS_FILTER_LOCAL_STORAGE_KEY) || '{}'
    );
    const response = await dispatchCreateUserSearchCriteria(store, {
      userId: readAssertedUserProfile(store).uuid,
      companyId: readAssertedCompanyId(store),
      name: name.value,
      criteria,
    });
    if (!response || !response.data) {
      throw new Error('Failed to create user search criteria');
    }
    isLoading.value = false;
    closeDialog();
    emits('created', response.data);
  } catch (e) {
    isLoading.value = false;
  }
};

const handleCancelClick = () => {
  closeDialog();
};
</script>
<style scoped lang="scss">
.form-label {
  font-weight: 900;
}
</style>
