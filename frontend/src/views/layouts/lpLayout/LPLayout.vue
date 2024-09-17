<template>
  <v-main>
    <LPHeader />
    <router-view></router-view>
    <LPFooter />
  </v-main>
</template>

<script setup lang="ts">
import LPFooter from '@/views/layouts/lpLayout/LPFooter.vue';
import LPHeader from '@/views/layouts/lpLayout/lpHeader/LPHeader.vue';
import { checkForNewRelease } from '@/utils/latestRelease';
import { onMounted } from 'vue';

onMounted(async () => {
  if (
    process.env.VUE_APP_ENV === 'production' ||
    process.env.VUE_APP_ENV === 'staging'
  ) {
    await checkForNewRelease();
  }
});
</script>

<style lang="scss" scoped></style>
