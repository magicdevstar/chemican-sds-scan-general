<template>
  <v-main class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-h4 text-center my-2">Contact Our Sales Team</div>
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="5" align-self="center">
              <v-img src="/img/mock.png" aspect-ratio="1.4" contain />
            </v-col>
            <v-col cols="10" md="5">
              <div class="text-body-1 text-center"></div>
              <BaseFormCard header="Our sales teams will reach out to you.">
                <template v-slot:content>
                  <v-card-text>
                    <InquryForm
                      :isValidForm.sync="isValidForm"
                      :email.sync="email"
                      :firstName.sync="firstName"
                      :lastName.sync="lastName"
                      :middleName.sync="middleName"
                      :companyName.sync="companyName"
                      :phone.sync="phone"
                      :department.sync="department"
                      :position.sync="position"
                      @update:isValidForm="isValidForm = $event"
                    />
                    <div class="text-body-1 text-center">
                      By clicking submit, you confirm that you consent to the
                      processing of your personal information in accordance with
                      our
                      <router-link to="/privacypolicy">
                        Privacy Policy </router-link
                      >and
                      <router-link to="/terms"> Terms of Use </router-link>.
                    </div>
                  </v-card-text>
                </template>
                <template v-slot:action>
                  <v-card-actions>
                    <BaseButtonSubmit
                      class="px-2"
                      text="Submit"
                      @click="submit"
                      :disabled="!isValidForm"
                      :isLoading="isLoading"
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
import InquryForm from '@/views/components/views/inqury/InquryFormEn.vue';

import { useInquiryComposable } from '@/views/composables/main/general/useInquiryEn';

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
  submit,
} = useInquiryComposable();
</script>

<style></style>
