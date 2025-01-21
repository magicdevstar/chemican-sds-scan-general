<template>
  <div>{{ $t(m.materials) }}</div>
</template>

<script setup lang="ts">
import { defineMessages } from '@/lib/i18n';

const m = defineMessages({
  materials: '材料',
});
</script>

<style scoped lang="scss"></style>
