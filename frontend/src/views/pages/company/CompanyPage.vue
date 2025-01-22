<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-column">
      <CompanyEditForm
        :disabled="!hasPermission(P.COMPANY_EDIT)"
        :name.sync="company.name"
        :phone.sync="company.phone"
        :plan-id="company.plan_id"
        :subscribed-at="company.subscribed_at"
        :renewed-at="company.renewed_at"
        :is-valid-form.sync="isValidForm"
        @update:isValidForm="isValidForm = $event"
      />
    </div>
    <div class="d-flex flex-column">
      <v-col cols="12" md="6" lg="4" xl="3">
        <v-row>
          <BaseButtonSubmit
            :text="$t(sharedMessages.update)"
            :disabled="!isValidForm || !hasPermission(P.COMPANY_EDIT)"
            @click="updateCompany"
          />
        </v-row>
      </v-col>
    </div>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue';

import {
  dispatchGetCompany,
  dispatchUpdateCompany,
} from '@/store/main/actionsMain';
import { store } from '@/store/index';
import { readCompany } from '@/store/main/getters';
import CompanyEditForm from '@/views/pages/company/CompanyEditForm.vue';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import sharedMessages from '@/lib/shared-messages';

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const isValidForm = ref<boolean>(false);
const company = reactive({ ...readCompany(store) });

const updateCompany = async (): Promise<void> => {
  const form = {
    name: company.name,
    phone: company.phone,
  };
  await dispatchUpdateCompany(store, {
    params: {
      companyId: company.uuid,
    },
    payload: form,
  });
  await dispatchGetCompany(store, { companyId: company.uuid });
};
</script>
