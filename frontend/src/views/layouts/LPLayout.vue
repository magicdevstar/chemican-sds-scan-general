<template>
  <v-main>
    <LPHeader />
    <router-view></router-view>
    <LPFooter />
  </v-main>
</template>

<script setup lang="ts">
import { onMounted } from 'vue';
import LPFooter from '@/views/components/common/LPFooter.vue';
import LPHeader from '@/views/components/common/LPHeader/LPHeader.vue';
import { checkForNewRelease } from '@/utils/latestRelease';

onMounted(async () => {
  if (process.env.NODE_ENV === 'production') {
    await checkForNewRelease();
  }
});
</script>

<style lang="scss" scoped></style>
