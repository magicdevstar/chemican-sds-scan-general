<template>
  <v-form ref="form" v-model="isValidForm" @submit.prevent="submit">
    <div class="white mt-10 mb-8 pa-12">
      <div :style="!isPaidUser ? { opacity: 0.3 } : {}">
        <div class="font-weight-bold" style="font-size: 15px !important">
          {{ $t(m.conditionsForRevision) }}
        </div>
        <div
          class="d-flex align-center mt-3"
          style="font-size: 15px !important"
        >
          <span class="mr-2">{{ $t(m.fromRevisionAndSupplierDate) }}</span>
          <span class="mr-2" style="">
            <v-select
              v-model="sdsExpirationYears"
              name="sds_expiration_years"
              :items="items"
              :disabled="!isPaidUser"
              dense
              outlined
              hide-details
              class="expiration-select"
            />
          </span>
          <span>{{ $t(m.expiration) }}</span>
        </div>
      </div>
      <v-alert v-if="!isPaidUser" outlined dark color="error" class="mt-7 mb-0">
        {{ $t(m.revisionStatusPurchaseRequired) }}
      </v-alert>
    </div>
    <BaseButtonSubmit
      v-if="isPaidUser"
      :text="$t(sharedMessages.update)"
      :disabled="!isValidForm || !hasPermission(P.COMPANY_EDIT) || !isAdmin"
      :is-loading="isLoading"
      width="auto"
      type="submit"
      style="height: 44px; font-weight: 700"
    />
  </v-form>
</template>

<script setup lang="ts">
import { defineMessages } from '@/lib/i18n';
import { reactive, ref } from 'vue';
import { VForm } from 'vuetify/lib/components';

import { store } from '@/store/index';
import sharedMessages from '@/lib/shared-messages';
import BaseButtonSubmit from '@/views/base/BaseButtonSubmit.vue';
import { readCompany } from '@/store/main/getters';
import { usePermissionComposable } from '@/composables/usePermission';
import { useUserComposable } from '@/composables/useUser';

import { PlanId, RoleId } from '@/lib/enum';
import { i18n } from '@/plugins/vue-i18n';
import {
  dispatchGetCompany,
  dispatchUpdateCompany,
} from '@/store/main/actionsMain';

const $t = i18n.t.bind(i18n);
const { user } = useUserComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const company = reactive({ ...readCompany(store) });

const isValidForm = ref<boolean>(false);
const form = ref<InstanceType<typeof VForm> | null>(null);
const isLoading = ref<boolean>(false);
const sdsExpirationYears = ref<number>(company.sds_expiration_years);
const items = Array.from({ length: 10 }, (_, i) => ({
  text: $t(sharedMessages.numberYears, { year: i + 1 }),
  value: i + 1,
}));

const isPaidUser = company.plan_id !== PlanId.FREE.value;
const isAdmin = user.role_id !== RoleId.USER_ADMIN.value;

const submit = async () => {
  if (!form.value) return;
  const valid = await form.value.validate();
  if (!valid) {
    return;
  }

  isLoading.value = true;
  await dispatchUpdateCompany(store, {
    params: {
      companyId: company.uuid,
    },
    payload: {
      sds_expiration_years: sdsExpirationYears.value,
    },
  });
  await dispatchGetCompany(store, { companyId: company.uuid });
  isLoading.value = false;
};

const m = defineMessages({
  expiration: '経過',
  conditionsForRevision: '要改訂になる条件',
  fromRevisionAndSupplierDate: 'SDS改訂日とサプライヤーへの確認日の両方から',
  revisionStatusPurchaseRequired:
    '「改訂ステータス設定オプション」を追加購入いただいたお客様がご利用になれる機能です。お求めの場合は、ケミカンメニューバー右上の「お問い合わせ」からお問い合わせください。',
});
</script>

<style>
.expiration-select {
  width: 110px;
  font-size: 15px;
}
.expiration-select .v-select__slot {
  padding: 8px 0 !important;
}
</style>
