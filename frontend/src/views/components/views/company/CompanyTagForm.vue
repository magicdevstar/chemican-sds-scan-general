<template>
  <v-form ref="form" v-model="isValidForm" @input="tagAddForm">
    <p class="mb-0">タグ名</p>
    <v-text-field
      :value="name"
      @input="tagName"
      :rules="[required]"
      name="name"
      label="タグ名"
      type="text"
      outlined
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import {
  required,
} from '@/lib/rule';

defineProps({
  name: {
    type: String,
    required: true,
  },
});

const isValidForm = ref<boolean>(false);
const form = ref<any | null>(null);

const emits = defineEmits<{
  (e: 'update:addTagForm', data: boolean): void;
  (e: 'update:name', data: string): void;
}>();

const tagAddForm = (e: boolean) => {
  emits('update:addTagForm', e);
};

const tagName = (e: string) => {
  emits('update:name', e);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>

<style></style>
