<template>
  <v-main>
    <AppBar @logout="logout" />
    <div class="main-container">
      <StatusBar></StatusBar>
      <div>
        <router-view></router-view>
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import AppBar from '@/views/components/views/dashboard/AppBar.vue';
import StatusBar from '@/views/components/views/dashboard/StatusBar.vue';

const emits = defineEmits<{
  (e: 'logout'): void;
}>();

const logout = (): void => {
  emits('logout');
};
</script>

<style lang="scss" scoped></style>
