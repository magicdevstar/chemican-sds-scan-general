<template>
  <v-btn
    v-bind:class="{ 'weight-bold': p.isBold }"
    depressed
    color="primary"
    :loading="isLoading"
    :width="width"
    :disabled="disabled"
    :data-cy="dataCy"
    @click="$emit('click')"
  >
    {{ text }}
  </v-btn>
</template>

<script setup lang="ts">
const p = defineProps({
  text: {
    type: String,
    default: '',
  },
  isLoading: {
    type: Boolean,
    default: false,
  },
  disabled: {
    type: Boolean,
    default: false,
  },
  width: {
    type: String,
    default: '100%',
  },
  dataCy: {
    type: String,
    default: 'submit',
    required: false,
  },
  isBold: {
    type: Boolean,
    default: false
  }
});
</script>

<style lang="scss" scoped>
.weight-bold {
  font-weight: bold;
}
</style>
