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
import { onMounted } from 'vue';
import AppBar from '@/views/components/views/dashboard/AppBar.vue';
import StatusBar from '@/views/components/views/dashboard/StatusBar.vue';
import { checkForNewRelease } from '@/utils/latestRelease';

const emits = defineEmits<{
  (e: 'logout'): void;
}>();

const logout = (): void => {
  emits('logout');
};

onMounted(async () => {
  if (process.env.NODE_ENV === 'production') {
    await checkForNewRelease();
  }
});
</script>

<style lang="scss" scoped></style>
