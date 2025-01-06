<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-column">
      <UserProfileEditForm
        :is-valid-form.sync="isValidForm"
        :email.sync="user.email"
        :first-name.sync="user.first_name"
        :last-name.sync="user.last_name"
        :middle-name.sync="user.middle_name"
        :phone.sync="user.phone"
        :is-subscribe.sync="user.is_subscribe"
        :departments.sync="user.departments"
        :position.sync="user.position"
        :role="user.role"
        :selectable-departments="selectableDepartments"
        @update:isValidForm="isValidForm = $event"
      />
    </div>
    <div class="d-flex flex-column">
      <v-col cols="12" md="6" lg="4" xl="3">
        <v-row>
          <BaseButtonSubmit
            text="更新する"
            :disabled="!isValidForm"
            :is-loading="isLoading"
            @click="updateCurrentUser"
          />
        </v-row>
      </v-col>
    </div>

    <div class="d-flex flex-column">
      <TwoFactorSettings v-if="readIsCompanySubscription(store)" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue';
import { store } from '@/store/index';
import {
  readCompany,
  readDepartments,
  readIsCompanySubscription,
} from '@/store/main/getters';
import {
  dispatchGetCompanyDepartments,
  dispatchGetCurrentUser,
} from '@/store/main/actionsMain';
import UserProfileEditForm from '@/views/pages/user/UserProfileEditForm.vue';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import { useUserComposable } from '@/composables/useUser';
import TwoFactorSettings from '@/views/components/views/twoFactorAuth/TwoFactorSettings.vue';

const isValidForm = ref(false);
const selectableDepartments = computed(() => readDepartments(store));

const { isLoading, user, updateCurrentUser } = useUserComposable();
onMounted(async (): Promise<void> => {
  await dispatchGetCurrentUser(store);
  await dispatchGetCompanyDepartments(store, {
    companyId: readCompany(store)['uuid'],
  });
});
</script>
