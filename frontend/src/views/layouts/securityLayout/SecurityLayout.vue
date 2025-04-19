<template>
  <v-main>
    <AppBar @logout="logout" />
    <div class="main-container">
      <StatusBar></StatusBar>
      <div class="section">
        <SecurityTab />
        <router-view></router-view>
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import AppBar from '@/views/dashboard/appBar/AppBar.vue';
import StatusBar from '@/views/dashboard/appBar/StatusBar.vue';
import SecurityTab from '@/views/layouts/securityLayout/SecurityTab.vue';

const emits = defineEmits<{
  (e: 'logout'): void;
}>();

const logout = (): void => {
  emits('logout');
};
</script>

<style lang="scss" scoped>
  .section {
    margin-top: 50px;
    max-width: 1000px;
    margin: auto;
  }
</style>