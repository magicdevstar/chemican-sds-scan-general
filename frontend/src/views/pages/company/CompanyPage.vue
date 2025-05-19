<template>
  <div class="companypage-layout">
    <v-tabs class="menu-tabs" background-color="#f7f8f9 !important">
      <v-tab v-for="(item, idx) in menu" :key="idx" class="menu-tab">{{
        $t(item)
      }}</v-tab>
      <v-tab-item
        class="px-0 pt-5 col-12"
        style="background-color: #f7f8f9 !important"
      >
        <div class="d-flex flex-column">
          <v-card elevation="0">
            <div class="d-flex flex-column">
              <CompanyProfileEditForm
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
          </v-card>
          <div class="d-flex flex-column mt-6 mb-10">
            <v-col cols="12" md="6" lg="4" xl="3">
              <v-row>
                <BaseButtonSubmit
                  :text="$t(sharedMessages.update)"
                  :disabled="!isValidForm || !hasPermission(P.COMPANY_EDIT)"
                  width="fit-content"
                  is-bold
                  @click="updateCompany"
                />
              </v-row>
            </v-col>
          </div>
          <v-card elevation="0">
            <CompanyContractView
              :plan-id="company.plan_id"
              :subscribed-at="company.subscribed_at"
              :renewed-at="company.renewed_at"
            />
          </v-card>
        </div>
      </v-tab-item>
    </v-tabs>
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
import CompanyProfileEditForm from '@/views/pages/company/CompanyProfileEditForm.vue';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import sharedMessages from '@/lib/shared-messages';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import CompanyContractView from './CompanyContractView.vue';

const $t = i18n.t.bind(i18n);
const m = defineMessages({
  profile: '基本情報',
});

const menu = [m.profile];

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

<style lang="scss" scoped>
.companypage-layout {
  padding: 20px 220px;
}

.v-tab--active {
  font-weight: bold;
}

.menu-tabs {
  position: relative;

  :deep(.v-slide-group__content)::before {
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    width: 100%;
    display: block;
    border: 1px solid #e0e0e0;
    box-sizing: border-box;
  }
}
</style>
