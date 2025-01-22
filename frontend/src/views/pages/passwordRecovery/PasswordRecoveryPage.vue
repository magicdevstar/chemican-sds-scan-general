<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <BaseFormCard :header="$t(m.passwordRecoveryTitle)">
            <template #content>
              <v-card-text>
                <PasswordRecoveryForm
                  :email.sync="email"
                  @update:isValidForm="isValidForm = $event"
                />
              </v-card-text>
            </template>
            <template #action>
              <v-card-actions>
                <BaseButtonSubmit
                  class="px-2 mb-2"
                  :text="$t(sharedMessages.passwordResetAction)"
                  :disabled="!isValidForm"
                  :is-loading="isLoading"
                  @click="submit"
                />
              </v-card-actions>
            </template>
          </BaseFormCard>
        </v-flex>
      </v-layout>
    </v-container>
  </v-main>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

import { store } from '@/store/index';
import { dispatchPasswordRecovery } from '@/store/main/actionsMain';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import PasswordRecoveryForm from '@/views/pages/passwordRecovery/PasswordRecoveryForm.vue';

const m = defineMessages({
  passwordRecoveryTitle: 'パスワード再発行',
});

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const email = ref<string>('');

const submit = async (): Promise<void> => {
  try {
    isLoading.value = true;

    const data = { username: email.value };

    await dispatchPasswordRecovery(store, data);
  } catch (e) {
    console.log(e);
  } finally {
    isLoading.value = false;
  }
};
</script>

<style></style>
