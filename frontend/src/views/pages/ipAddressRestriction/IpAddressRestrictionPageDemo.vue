<template>
  <div class="page-demo">
    <div class="section">
      <div class="overlay" />
      <div class="action-buttons">
        <v-btn color="primary">
          <v-icon left>mdi-plus</v-icon>
          {{ $t(m.addWhitelistIp) }}
        </v-btn>
      </div> 
      <IpAddressTable
        class="d-flex flex-column"
        :ip-address-list="dummyList"
        @refresh:ipAddressList="dummyFunction"/>
    </div>
    <div class="notice">
      {{ $t(m.noticeItem) }}
    </div>
  </div>
</template>

<script setup lang="ts">
  import { CompanyWhiteListIpGetResponse } from '@/interfaces/api/general/company';
  import { defineMessages } from '@/lib/i18n';

  import IpAddressTable from '@/views/pages/ipAddressRestriction/IpAddressTable.vue';

  const m = defineMessages({
    addWhitelistIp: 'ホワイトIPリストを追加',
    noticeItem: '「IPアドレス制限オプション」を追加購入いただいたお客様がご利用になれる機能です。お求めの場合は、ケミカンメニューバー右上の「お問い合わせ」からお問い合わせください。'
  });

  const dummyList: CompanyWhiteListIpGetResponse['data'] = [
    {
      id: '1',
      company_id: '1',
      ip_address: '99.99.999.991',
      name: '東京本社',
      created_at: '2024-11-11T11:11:11.000000',
      updated_at: '2024-11-11T11:11:11.000000',
    },
    {
      id: '2',
      company_id: '1',
      ip_address: '99.99.999.992',
      name: '関西支店',
      created_at: '2024-11-11T11:11:11.000000',
      updated_at: '2024-11-11T11:11:11.000000',
    },
    {
      id: '3',
      company_id: '1',
      ip_address: '99.99.999.993',
      name: '九州支店',
      created_at: '2024-11-11T11:11:11.000000',
      updated_at: '2024-11-11T11:11:11.000000',
    }
  ];

  // eslint-disable-next-line @typescript-eslint/no-empty-function
  const dummyFunction = () => {};
</script>

<style lang="scss" scoped>
  .page-demo {
    padding: 50px;
    border-radius: 8px;
    background: #FFF;
  }

  .overlay {
    position: absolute;
    top: 0;
    left: 0;
    bottom: 0;
    right: 0;
    background-color: rgba(255, 255, 255, 0.8);
    z-index: 9999;
  }

  .action-buttons {
    margin-bottom: 30px;
  }

  .section {
    position: relative;
    pointer-events: none;
  }

  .notice {
    margin-top: 30px;
    display: flex;
    padding: 12px 16px;
    justify-content: center;
    align-items: center;
    border: 1px solid var(--standart-theme-error, #FF5252);
    color: #FF5252;
  }
</style>