<template>
  <v-tooltip bottom :max-width="500" :disabled="text.length <= props.maxLength">
    <template #activator="{ on, attrs }">
      <v-chip
        close
        small
        v-bind="attrs"
        v-on="on"
        @click:close="emits('click:close')"
      >
        {{ truncate(props.text, props.maxLength) }}
      </v-chip>
    </template>
    <span>{{ props.text }}</span>
  </v-tooltip>
</template>
<script setup lang="ts">
import { truncate } from '@/utils/string';

const props = withDefaults(
  defineProps<{
    text: string;
    maxLength?: number;
  }>(),
  {
    maxLength: 45,
  }
);

const emits = defineEmits<{
  (e: 'click:close'): void;
}>();
</script>

<style scoped lang="scss"></style>
