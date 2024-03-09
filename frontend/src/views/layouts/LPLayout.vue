<template>
  <v-main>
    <LPHeader />
    <router-view></router-view>
    <LPFooter />
  </v-main>
</template>

<script setup lang="ts">
import LPFooter from '@/views/components/common/LPFooter.vue';
import LPHeader from '@/views/components/common/LPHeader/LPHeader.vue';
</script>

<style lang="scss" scoped></style>
