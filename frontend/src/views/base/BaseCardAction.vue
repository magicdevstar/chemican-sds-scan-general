<template>
  <v-card-actions>
    <v-btn
      v-if="isDeletable"
      color="error"
      text
      :disabled="!valid"
      @click="postDelete"
    >
      {{ $t(sharedMessages.execute) }}
    </v-btn>
    <v-spacer />
    <v-btn color="cancel" text @click="deactivate">
      {{ $t(sharedMessages.cancel) }}
    </v-btn>
    <v-btn
      v-if="isSubmittable"
      color="primary"
      text
      :disabled="!valid"
      @click="submit"
    >
      {{ $t(sharedMessages.execute) }}
    </v-btn>
  </v-card-actions>
</template>

<script setup lang="ts">
import sharedMessages from '@/lib/shared-messages';

defineProps({
  isSubmittable: {
    type: Boolean,
    required: false,
    default: false,
  },
  isDeletable: {
    type: Boolean,
    required: false,
    default: false,
  },
  valid: {
    type: Boolean,
    required: false,
    default: false,
  },
});

const emits = defineEmits<{
  (e: 'deactivate'): void;
  (e: 'submit'): void;
  (e: 'delete'): void;
}>();

const deactivate = (): void => {
  emits('deactivate');
};

const submit = (): void => {
  emits('submit');
};

const postDelete = (): void => {
  emits('delete');
};
</script>
