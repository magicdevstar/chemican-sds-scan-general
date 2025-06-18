<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-h4 text-center my-2">
            {{ $t(m.freeTrial) }}
          </div>
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="5">
              <v-img src="/img/mock.png" aspect-ratio="1.4" contain />
              <div class="text-body-1 text-center">
                {{ $t(m.tryScanFeature) }}
              </div>
            </v-col>
            <v-col cols="10" md="5">
              <div class="text-body-1 text-center">
                {{ $t(m.fillForm) }}
              </div>
              <BaseFormCard :header="$t(m.useImmediately)">
                <template #content>
                  <v-card-text>
                    <SignUpForm
                      :is-valid-form.sync="isValidForm"
                      :email.sync="email"
                      :first-name.sync="firstName"
                      :last-name.sync="lastName"
                      :middle-name.sync="middleName"
                      :company-name.sync="companyName"
                      :phone.sync="phone"
                      :department.sync="department"
                      :position.sync="position"
                      :password.sync="password"
                      @update:isValidForm="isValidForm = $event"
                    />
                    <div class="terms-wrapper">
                      <input
                        v-model="checkedTerm"
                        class="term-checkbox"
                        type="checkbox"
                      />
                      <div class="text-body-1 text-center">
                        <router-link to="/privacypolicy" target="_blank">
                          {{ $t(sharedMessages.privacyPolicy) }} </router-link
                        >{{ $t(sharedMessages.and) }}
                        <router-link to="/terms" target="_blank">
                          {{ $t(sharedMessages.termsOfService) }} </router-link
                        >{{ $t(m.agree) }}
                      </div>
                    </div>

                    <div class="recaptcha-wrapper">
                      <div
                        class="g-recaptcha"
                        :data-sitekey="siteKey"
                        data-action="signup"
                        data-callback="verifyRecaptchaCallback"
                        :data-hl="compatibleLocale"
                      ></div>
                    </div>

                    <div
                      class="text-caption text-center red--text mt-3 preline"
                    >
                      {{ $t(m.chemikanDescription) }}
                    </div>
                  </v-card-text>
                </template>
                <template #action>
                  <v-card-actions>
                    <BaseButtonSubmit
                      class="px-2"
                      :text="$t(m.useKemikanFree)"
                      :disabled="
                        !(isValidForm && checkedTerm && isRecaptchaVerified)
                      "
                      :is-loading="isLoading"
                      data-cy="signup-button"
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
import SignUpForm from '@/views/pages/signUp/SignUpForm.vue';
import { useSignUpComposable } from '@/composables/useSignUp';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { readUserLocale } from '@/store/main/getters';
import { store } from '@/store/index';

const locale = computed(() => readUserLocale(store));
const compatibleLocale = locale.value.split('-')[0];

const m = defineMessages({
  freeTrial: '無料トライアルをお試しください',
  tryScanFeature: 'SDSスキャン機能を10件までお試しいただけます',
  fillForm: '以下のフォームを入力してください。',
  useImmediately: '登録後、すぐにお使いいただけます',
  agree: 'に同意に同意する',
  chemikanDescription:
    'ケミカンは、SDSを一元管理する法人向けのツールです。\nSDSの一元管理以外の目的でケミカンを利用されていると弊社が判断したは、お客様の利用を断り、又はお客様としての登録を抹消する場合が有ります。\nお客様に事前に通知することなく、本サービスの利用の全部または一部を制限または停止、もしくはお客様としての登録を抹消することができるものとします。',
  useKemikanFree: 'ケミカンを無料で使う',
});

declare global {
  interface Window {
    verifyRecaptchaCallback: (response: string) => void;
  }
}

const checkedTerm = ref(false);
const isRecaptchaVerified = ref(
  process.env.VUE_APP_ENV === 'e2e' ? true : false
);
const siteKey = ref(process.env.VUE_APP_SITE_KEY);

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
  password,
  recaptchaToken,
  submit,
} = useSignUpComposable();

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
.preline {
  white-space: pre-line;
}

.terms-wrapper {
  display: flex;
  justify-content: center;
}

.term-checkbox {
  margin-right: 12px;
}

.recaptcha-wrapper {
  display: flex;
  justify-content: center;
  margin-top: 20px;
}
</style>
