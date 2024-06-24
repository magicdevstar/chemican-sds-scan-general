<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-h4 text-center my-2">無料トライアル</div>
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="5">
              <v-img src="/img/mock.png" aspect-ratio="1.4" contain />
              <div class="text-body-1 text-center">
                SDSスキャン機能を10件までお試しいただけます
              </div>
            </v-col>
            <v-col cols="10" md="5">
              <div class="text-body-1 text-center">
                以下のフォームを入力してください。
              </div>
              <BaseFormCard header="登録後、すぐにお使いいただけます">
                <template v-slot:content>
                  <v-card-text>
                    <SignUpForm
                      :isValidForm.sync="isValidForm"
                      :email.sync="email"
                      :firstName.sync="firstName"
                      :lastName.sync="lastName"
                      :middleName.sync="middleName"
                      :companyName.sync="companyName"
                      :phone.sync="phone"
                      :department.sync="department"
                      :position.sync="position"
                      :password.sync="password"
                      @update:isValidForm="isValidForm = $event"
                    />
                    <div class="terms-wrapper">
                      <input
                        class="term-checkbox"
                        type="checkbox"
                        v-model="checkedTerm"
                      />
                      <div class="text-body-1 text-center">
                        <router-link to="/privacypolicy" target="_blank">
                          プライバシーポリシー </router-link
                        >及び
                        <router-link to="/terms" target="_blank">
                          利用規約 </router-link
                        >に同意に同意する
                      </div>
                    </div>
                    <div class="text-caption text-center red--text mt-3">
                      ケミカンは、SDSを一元管理する法人向けのツールです。<br />
                      SDSの一元管理以外の目的でケミカンを利用されていると弊社が判断したは、お客様の利用を断り、又はお客様としての登録を抹消する場合が有ります。<br />
                      お客様に事前に通知することなく、本サービスの利用の全部または一部を制限または停止、もしくはお客様としての登録を抹消することができるものとします。
                    </div>
                  </v-card-text>
                </template>
                <template v-slot:action>
                  <v-card-actions>
                    <BaseButtonSubmit
                      class="px-2"
                      text="ケミカンを無料で使う"
                      @click="submit"
                      :disabled="!(isValidForm && checkedTerm)"
                      :isLoading="isLoading"
                      dataCy="signup-button"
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
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import SignUpForm from '@/views/components/views/signup/SignUpForm.vue';
import { useSignUpComposable } from '@/views/composables/main/general/useSignUp';
import { ref } from 'vue';

const checkedTerm = ref(false);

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
  submit,
} = useSignUpComposable();
</script>

<style lang="scss">
.terms-wrapper {
  display: flex;
  justify-content: center;
}

.term-checkbox {
  margin-right: 12px;
}
</style>
