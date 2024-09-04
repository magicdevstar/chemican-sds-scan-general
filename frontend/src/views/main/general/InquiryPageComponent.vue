<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-h4 text-center my-2">ケミカン資料ダウンロード</div>
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="5" align-self="center">
              <v-img src="/img/mock.png" aspect-ratio="1.4" contain />
            </v-col>
            <v-col cols="10" md="5">
              <div class="text-body-1 text-center">
                入力されたメールアドレスに、<br />
                資料をお送りいたします。
              </div>
              <BaseFormCard
                header="「3分でわかるケミカン」の資料をダウンロード"
              >
                <template #content>
                  <v-card-text>
                    <InquryForm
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
                    <div class="text-body-1 text-center">
                      <router-link to="/privacypolicy">
                        プライバシーポリシー </router-link
                      >及び
                      <router-link to="/terms"> 利用規約 </router-link
                      >に同意して、<br />「資料請求」をクリックして進んでください。
                    </div>

                    <div class="recaptcha-wrapper">
                      <div
                        class="g-recaptcha"
                        :data-sitekey="siteKey"
                        data-action="download"
                        data-callback="verifyRecaptchaCallback"
                      ></div>
                    </div>
                  </v-card-text>
                </template>
                <template #action>
                  <v-card-actions>
                    <BaseButtonSubmit
                      class="px-2"
                      text="資料請求"
                      :disabled="!(isValidForm && isRecaptchaVerified)"
                      :is-loading="isLoading"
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
import { ref, onMounted } from 'vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import InquryForm from '@/views/components/views/inqury/InquryForm.vue';

import { useInquiryComposable } from '@/views/composables/main/general/useInquiry';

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
</style>
