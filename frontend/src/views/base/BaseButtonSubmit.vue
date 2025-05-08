<template>
  <v-btn
    class="submit-btn"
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
defineProps({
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
    default: 'fit-content',
  },
  dataCy: {
    type: String,
    default: 'submit',
    required: false,
  },
});
</script>

<style lang="scss" scoped>
.submit-btn {
  font-weight: bold;
}
</style>
