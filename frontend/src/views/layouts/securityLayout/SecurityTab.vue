<template>
  <ul class="security-tab">
    
    <li class="tab-item">
      <router-link
        :to="{name: 'ipAddressRestriction'}"
        :class="['link', { active: $route.name === 'ipAddressRestriction'}]">
          IPアドレス制限
      </router-link>
    </li>
    <v-tooltip bottom>
        <template #activator="tooltipActivator">
          <li
          class="tab-item"
          v-bind="{ ...tooltipActivator.attrs}"
          v-on="{ ...tooltipActivator.on}">
            <span class="link">二要素認証</span>
          </li>
        </template>
        近日実装予定です
      </v-tooltip> 
      <v-tooltip bottom>
        <template #activator="tooltipActivator">
          <li
          class="tab-item"
          v-bind="{ ...tooltipActivator.attrs}"
          v-on="{ ...tooltipActivator.on}">
            <span class="link">SAML認証</span>
          </li>
        </template>
        近日実装予定です
      </v-tooltip> 
  </ul>
</template>

<script setup lang="ts">
</script>

<style lang="scss" scoped>

.security-tab {
  padding: 0;
  margin-bottom: 50px;
  display: flex;
  flex-direction: row;
  align-items: center;
  border-bottom: 1px solid #E0E0E0;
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