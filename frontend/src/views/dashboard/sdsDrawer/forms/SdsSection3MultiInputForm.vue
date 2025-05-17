<template>
  <v-form ref="form" :value="isValid" @input="updateIsValid">
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col>
          <v-text-field
            v-for="(d, index) in data"
            :key="`${index}`"
            :readonly="!isEditing"
            :rules="[]"
            :value="d"
            :label="label"
            outlined
            hide-details
            class="mb-2"
            @input="updateData($event, index)"
          />

          <v-btn
            color="primary"
            outlined
            class="mt-4"
            @click="add"
          >
            <v-icon left>mdi-plus</v-icon>
            {{ $t(sharedMessages.addAction)}}
          </v-btn>
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { VForm } from 'vuetify/lib/components';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);
const props = defineProps<{
  isEditing: boolean;
  isValid: boolean;
  data: string[];
  label: string;
}>();

const form = ref<InstanceType<typeof VForm> | null>(null);

const emits = defineEmits<{
  (e: 'update:isValid', value: boolean): void;
  (e: 'update:data', value: string[]): void;
}>();

const updateIsValid = (value: boolean) => {
  emits('update:isValid', value);
};

const updateData = (value: string, index: number) => {
  const data = [...props.data];
  data[index] = value;
  emits('update:data', data);
};

const add = () => {
  emits('update:data', [...props.data, '']);
};

onMounted(() => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
