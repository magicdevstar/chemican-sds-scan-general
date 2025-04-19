<template>
  <PageDemo v-if="!isIpAddressRestrictionActive" />
  <div v-else>
    <div class="cation">
      <p class="title">
        <AlertOctagonOutlineIcon class="icon" />
        {{ $t(m.whitelistIpNotice) }}
      </p>
      <ul class="notice">
        <li>{{ $t(m.noticeItem1) }}</li>
        <li>{{ $t(m.noticeItem2) }}</li>
        <li>{{ $t(m.noticeItem3) }}</li>
        <li>{{ $t(m.noticeItem4) }}</li>
      </ul>
    </div>
    <div class="section">
      <div class="action-buttons">
        <AddIpAddress
          @refresh:ipAddressList="getCompanyWhitelistIp"
        />
      </div>
      <IpAddressTable
        class="d-flex flex-column"
        :ip-address-list="ipAddressList"
        @refresh:ipAddressList="getCompanyWhitelistIp"/>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import { store } from '@/store/index';
import {
  dispatchGetCompanyWhitelistIp,
} from '@/store/main/actionsMain';
import { readCompanyId } from '@/store/main/getters';
import AlertOctagonOutlineIcon from '@/views/icons/AlertOctagonOutlineIcon.vue';

import IpAddressTable from '@/views/pages/ipAddressRestriction/IpAddressTable.vue';
import AddIpAddress from '@/views/pages/ipAddressRestriction/AddIpAddress.vue';
import PageDemo from '@/views/pages/ipAddressRestriction/IpAddressRestrictionPageDemo.vue';
import { CompanyWhiteListIpGetResponse } from '@/interfaces/api/general/company';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  whitelistIpNotice: 'ホワイトリストIPアドレス登録時の注意事項',
  noticeItem1:
    'ホワイトリストIPアドレスが登録されていない場合、全てのIPアドレスからのアクセスが許可されます。',
  noticeItem2:
    'ホワイトリストIPアドレスが登録されている場合、登録されているIPアドレスからのアクセスのみが許可されます。',
  noticeItem3:
    '最初にIPアドレスを登録する際は、必ず許可したいIPアドレスからアクセスしてください。初回登録IPアドレスとアクセスIPアドレスが一致しない場合は、登録できません。',
  noticeItem4:
    '名前変更したい場合は、一度IPアドレスを削除して、再登録時に名前を設定してください。',
});

const ipAddressList = ref<CompanyWhiteListIpGetResponse['data']>([]);

const { isFeatureActive, COMPANY_FEATURES } =
  useCompanyFeatureComposable();

const isIpAddressRestrictionActive = computed(() => (
  isFeatureActive(COMPANY_FEATURES.MANAGE_IP_ADDRESS)
));

const getCompanyWhitelistIp = async (): Promise<void> => {
  const response = await dispatchGetCompanyWhitelistIp(store, {
    companyId: readCompanyId(store),
  });

  ipAddressList.value = response.data;
};

onMounted(async () => {
  await getCompanyWhitelistIp();
});
</script>

<style lang="scss" scoped>
  .cation {
    padding: 25px;
    border-radius: 4px;
    border: 1px solid var(--chemican-green, #0F8277);

    .title {
      display: flex;
      flex-direction: row;
      align-items: center;
      color: var(--chemican-green, #0F8277);
      font-size: 15px;
      font-weight: bold;

      .icon {
        margin-right: 8px;
      }
    }

    .notice {
      li {
        list-style: disc;
      }
    }
  }

  .section {
    margin-top: 30px;
    padding: 50px;
    border-radius: 8px;
    background: #FFF;
  }

  .action-buttons {
    margin-bottom: 30px;
  }
</style>

