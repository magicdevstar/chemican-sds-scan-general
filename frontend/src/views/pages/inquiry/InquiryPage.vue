<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-h4 text-center my-2">{{ $t(m.title) }}</div>
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="5" align-self="center">
              <v-img src="/img/mock.png" aspect-ratio="1.4" contain />
            </v-col>
            <v-col cols="10" md="5">
              <div class="text-body-1 text-center preline">
                {{ $t(m.emailInfo) }}
              </div>
              <BaseFormCard :header="$t(m.formHeader)">
                <template #content>
                  <v-card-text>
                    <InquiryForm
                      :is-valid-form.sync="isValidForm"
                      :email.sync="email"
                      :first-name.sync="firstName"
                      :last-name.sync="lastName"
                      :middle-name.sync="middleName"
                      :company-name.sync="companyName"
                      :phone.sync="phone"
                      :department.sync="department"
                      :position.sync="position"
                      @update:isValidForm="isValidForm = $event"
                    />
                    <div class="text-body-1 text-center preline">
                      <router-link to="/privacypolicy">
                        {{ $t(sharedMessages.privacyPolicy) }}
                      </router-link>
                      {{ $t(sharedMessages.and) }}
                      <router-link to="/terms">
                        {{ $t(sharedMessages.termsOfService) }}
                      </router-link>
                      {{ $t(m.agreeAndProceed) }}
                    </div>

                    <div class="recaptcha-wrapper">
                      <div
                        class="g-recaptcha"
                        :data-sitekey="siteKey"
                        data-action="download"
                        data-callback="verifyRecaptchaCallback"
                        :data-hl="compatibleLocale"
                      ></div>
                    </div>
                  </v-card-text>
                </template>
                <template #action>
                  <v-card-actions>
                    <BaseButtonSubmit
                      class="px-2"
                      :text="$t(m.requestMaterials)"
                      :disabled="!(isValidForm && isRecaptchaVerified)"
                      :is-loading="isLoading"
                      data-hl="ja"
                      @click="submit"
                    />
                  </v-card-actions>
                </template>
              </BaseFormCard>
            </v-col>
          </v-row>
        </v-flex>
      </v-layout>
    </v-container>
  </v-main>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import InquiryForm from '@/views/pages/inquiry/InquiryForm.vue';

import { useInquiryComposable } from '@/composables/useInquiry';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { readUserLocale } from '@/store/main/getters';
import { store } from '@/store/index';

const locale = computed(() => readUserLocale(store));
const compatibleLocale = locale.value.split('-')[0];

const m = defineMessages({
  title: 'ケミカン資料ダウンロード',
  emailInfo: '入力されたメールアドレスに、\n資料をお送りいたします。',
  formHeader: '「3分でわかるケミカン」の資料をダウンロード',
  agreeAndProceed: 'に同意して、\n「資料請求」をクリックして進んでください。',
  requestMaterials: '資料請求',
});

declare global {
  interface Window {
    verifyRecaptchaCallback: (response: string) => void;
  }
}

const siteKey = ref(process.env.VUE_APP_SITE_KEY);
const isRecaptchaVerified = ref(false);

const {
  isValidForm,
  isLoading,
  firstName,
  lastName,
  middleName,
  phone,
  department,
  position,
  companyName,
  email,
  recaptchaToken,
  submit,
} = useInquiryComposable();

window.verifyRecaptchaCallback = (response: string) => {
  recaptchaToken.value = response;
  isRecaptchaVerified.value = !!response;
};

onMounted(() => {
  const recaptchaScript = document.createElement('script');
  recaptchaScript.src = 'https://www.google.com/recaptcha/enterprise.js';
  recaptchaScript.async = true;
  recaptchaScript.defer = true;
  document.body.appendChild(recaptchaScript);
});
</script>

<style lang="scss">
.recaptcha-wrapper {
  display: flex;
  justify-content: center;
  margin-top: 20px;
}
.preline {
  white-space: pre-line;
}
</style>
