<template>
  <ul class="security-tab">
    <li class="tab-item">
      <router-link
        :to="{ name: 'ipAddressRestriction' }"
        :class="['link', { active: $route.name === 'ipAddressRestriction' }]"
      >
        {{ $t(m.ipAddressRestriction) }}
      </router-link>
    </li>
    <v-tooltip bottom>
      <template #activator="tooltipActivator">
        <li
          class="tab-item"
          v-bind="{ ...tooltipActivator.attrs }"
          v-on="{ ...tooltipActivator.on }"
        >
          <span class="link">{{ $t(sharedMessages.password) }}</span>
        </li>
      </template>
      {{ $t(m.developing) }}
    </v-tooltip>
    <v-tooltip bottom>
      <template #activator="tooltipActivator">
        <li
          class="tab-item"
          v-bind="{ ...tooltipActivator.attrs }"
          v-on="{ ...tooltipActivator.on }"
        >
          <span class="link">{{ $t(m.loggedInStateRetentionPeriod) }}</span>
        </li>
      </template>
      {{ $t(m.developing) }}
    </v-tooltip>
    <v-tooltip bottom>
      <template #activator="tooltipActivator">
        <li
          class="tab-item"
          v-bind="{ ...tooltipActivator.attrs }"
          v-on="{ ...tooltipActivator.on }"
        >
          <span class="link">{{
            $t(sharedMessages.twoFactorAuthentication)
          }}</span>
        </li>
      </template>
      {{ $t(m.developing) }}
    </v-tooltip>
    <v-tooltip bottom>
      <template #activator="tooltipActivator">
        <li
          class="tab-item"
          v-bind="{ ...tooltipActivator.attrs }"
          v-on="{ ...tooltipActivator.on }"
        >
          <span class="link">{{ $t(m.samlAuthentication) }}</span>
        </li>
      </template>
      {{ $t(m.developing) }}
    </v-tooltip>
  </ul>
</template>

<script setup lang="ts">
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  ipAddressRestriction: 'IPアドレス制限',
  password: 'パスワード',
  loggedInStateRetentionPeriod: 'ログイン状態保持期間',
  samlAuthentication: 'SAML認証',
  developing: '開発中...',
});
</script>

<style lang="scss" scoped>
.security-tab {
  padding: 0;
  margin-bottom: 50px;
  display: flex;
  flex-direction: row;
  align-items: center;
  border-bottom: 1px solid #e0e0e0;
}

.tab-item {
  margin-bottom: -1px;
}

.link {
  display: block;
  padding: 16px 30px;
  text-decoration: none;
  color: #666;

  &.active {
    color: #067857;
    font-weight: bold;
    border-bottom: 2px solid #067857;
  }
}
</style>
