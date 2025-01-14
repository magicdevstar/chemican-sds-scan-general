<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-row align-center">
      <v-dialog v-model="dialog" width="500" :retain-focus="false">
        <template #activator="dialogActivator">
          <v-tooltip bottom>
            <template #activator="tooltipActivator">
              <v-btn
                :disabled="!hasPermission(P.ALLOWED_IP_ADDRESS_CREATE)"
                class="ml-5 custom-form-item primary--text"
                outlined
                v-bind="{
                  ...tooltipActivator.attrs,
                  ...dialogActivator.attrs,
                }"
                v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
              >
                <v-icon left>mdi-plus</v-icon>
                {{ $t(m.addWhitelistIp) }}
              </v-btn>
            </template>
            <span>{{ $t(m.addWhitelistIpTooltip) }}</span>
          </v-tooltip>
        </template>

        <v-card>
          <v-card-title class="text-h5 lighten-2">
            {{ $t(m.addWhitelistIpTitle) }}
          </v-card-title>
          <v-card-text>
            <CompanyWhitelistIpForm
              :ip-address.sync="ipAddress"
              :name.sync="name"
              :client-ip="clientIp"
              @update:isValidForm="isValidForm = $event"
            />
          </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="dialog = false">
              {{ $t(sharedMessages.cancel) }}
            </v-btn>
            <v-btn color="primary" text @click="createCompanyWhitelistIp">
              {{ $t(sharedMessages.create) }}
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>
    </div>
    <div class="d-flex flex-row fill-height">
      <v-card class="mt-2" color="secondary" outlined width="100%">
        <v-card-text>
          <div class="text-body1 text-left my-2">
            <v-icon large color="black">mdi-information</v-icon>
            {{ $t(m.whitelistIpNotice) }}
          </div>
          <ul>
            <li>
              {{ $t(m.noticeItem1) }}
            </li>
            <li>
              {{ $t(m.noticeItem2) }}
            </li>
            <li>
              {{ $t(m.noticeItem3) }}
            </li>
            <li>
              {{ $t(m.noticeItem4) }}
            </li>
          </ul>
        </v-card-text>
      </v-card>
    </div>
    <div class="d-flex flex-column">
      <CompanyWhitelistIpsTable
        :whitelist-ips="whitelistIps"
        @deleteCompanyWhitelistIp="deleteCompanyWhitelistIp"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { CompanyWhitelistIpCreateRequestBody } from '@/interfaces/api/general/company';
import { store } from '@/store/index';
import {
  dispatchCreateCompanyWhitelistIp,
  dispatchDeleteCompanyWhitelistIp,
  dispatchGetClientIp,
  dispatchGetCompanyWhitelistIp,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import CompanyWhitelistIpForm from '@/views/pages/companyWhiteListIps/CompanyWhitelistIpForm.vue';
import CompanyWhitelistIpsTable, {
  WhitelistIp,
} from '@/views/pages/companyWhiteListIps/CompanyWhitelistIpsTable.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  addWhitelistIp: 'ホワイトリストIPアドレスを追加する',
  addWhitelistIpTooltip: 'アクセスを許可するIPアドレスを追加します。',
  addWhitelistIpTitle: 'ホワイトリストIPアドレスを追加',
  whitelistIpNotice: 'ホワイトリストIPアドレス登録時の注意事項',
  noticeItem1:
    'ホワイトリストIPアドレスが登録されていない場合、全てのIPアドレスからのアクセスが許可されます。',
  noticeItem2:
    'ホワイトリストIPアドレスが登録されている場合、登録されているIPアドレスからのアクセスのみが許可されます。',
  noticeItem3:
    '最初にIPアドレスを登録する際は、必ず許可したいIPアドレスからアクセスしてください。初回登録IPアドレスとアクセスIPアドレスが一致しない場合は、登録できません。',
  noticeItem4:
    '名前変更したい場合は、一度IPアドレスを削除して、再登録時に名前を設定してください。',
  clientIpFetching: 'IPアドレスを取得中です...',
});

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const dialog = ref<boolean>(false);
const isValidForm = ref<boolean>(false);
const ipAddress = ref<string>('');
const name = ref<string>('');
const whitelistIps = ref<Array<WhitelistIp>>([]);
const clientIp = ref<string>($t(m.clientIpFetching));

const resetForm = (): void => {
  ipAddress.value = '';
  name.value = '';
};

const getCompanyWhitelistIp = async (): Promise<void> => {
  whitelistIps.value.splice(0);

  const response = await dispatchGetCompanyWhitelistIp(store, {
    companyId: readCompany(store)['uuid'],
  });
  if (response) {
    whitelistIps.value.push(
      ...response.data.map((x) => {
        return {
          ipAddress: x.ip_address,
          name: x.name,
          created_at: x.created_at,
        };
      })
    );
  }
};

const createCompanyWhitelistIp = async (): Promise<void> => {
  dialog.value = false;

  const form: CompanyWhitelistIpCreateRequestBody = {
    ip_address: ipAddress.value,
    name: name.value,
  };

  await dispatchCreateCompanyWhitelistIp(store, {
    payload: form,
    companyId: readCompany(store)['uuid'],
  });
  await getCompanyWhitelistIp();
  resetForm();
};

const deleteCompanyWhitelistIp = async (ipAddress: string): Promise<void> => {
  dialog.value = false;

  await dispatchDeleteCompanyWhitelistIp(store, {
    companyId: readCompany(store)['uuid'],
    ipAddress: ipAddress,
  });
  await getCompanyWhitelistIp();
};

const getClientIp = async (): Promise<void> => {
  const response = await dispatchGetClientIp(store);
  if (response) {
    clientIp.value = response.data['ip_address'];
  }
};

onMounted(async () => {
  await getCompanyWhitelistIp();
  await getClientIp();
});
</script>
