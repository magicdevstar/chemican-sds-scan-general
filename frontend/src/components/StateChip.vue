<template>
  <v-chip
    small
    color="white"
    text-color="white"
    :close="hasCloseEvent"
    :class="props.addClass"
    @click:close="emits('closeEvent')"
  >
    {{ props.value }}
  </v-chip>
</template>

<script setup lang="ts">
import { defineProps, defineEmits, useListeners } from 'vue';
const props = defineProps<{
  value: string;
  addClass?: string;
}>();
const emits = defineEmits<{
  (e: 'closeEvent'): void;
}>();
const listeners = useListeners();
const hasCloseEvent = !!listeners.closeEvent;
</script>

<style scoped>
.v-chip.before {
  background: #616161 !important;
}
.v-chip.analyzing {
  background: #1976d2 !important;
}
.v-chip.complete {
  background: #4caf50 !important;
}
.v-chip.impossible {
  background: #ff5252 !important;
}
.v-chip.check {
  background: #fb8c00 !important;
}
</style>
