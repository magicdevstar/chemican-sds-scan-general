<template>
  <v-tooltip bottom :max-width="500" :disabled="text.length <= props.maxLength">
    <template #activator="{ on, attrs }">
      <v-chip
        close
        small
        :color="props.color"
        :label="props.label"
        :disabled="props.disabled"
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
    color?: string;
    label?: boolean;
    disabled?: boolean;
  }>(),
  {
    maxLength: 45,
    color: undefined,
    label: false,
    disabled: false,
  }
);

const emits = defineEmits<{
  (e: 'click:close'): void;
}>();
</script>

<style scoped lang="scss"></style>
