<template>
  <v-btn class="copy-button" small @click="copyText(copyValue)">{{
    text
  }}</v-btn>
</template>
<script setup lang="ts">
import { copyText } from '@/utils/clipboard';

defineProps<{
  text: string;
  copyValue: string;
}>();
</script>

<style scoped lang="scss">
.copy-button {
  pointer-events: auto;
}
</style>
