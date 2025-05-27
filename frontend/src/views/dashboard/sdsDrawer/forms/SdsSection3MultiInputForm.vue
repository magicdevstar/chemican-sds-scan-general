<template>
  <v-form ref="form" :value="isValid" @input="updateIsValid">
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col>
          <div
            v-for="(d, index) in data"
            :key="`${index}`"
            class="d-flex align-center"
          >
            <v-text-field
              :readonly="!isEditing"
              :rules="[]"
              :value="d"
              :label="label"
              outlined
              hide-details
              class="mb-2 mr-2"
              @input="updateData($event, index)"
            />

            <v-btn
              v-if="index !== 0"
              x-small
              fab
              depressed
              color="error"
              @click="handleDeleteClick(index)"
            >
              <v-icon>mdi-delete</v-icon>
            </v-btn>
            <div v-else class="space"></div>
          </div>

          <v-btn
            color="primary"
            outlined
            class="mt-4"
            :disabled="data.some((d) => d === '')"
            @click="handleAddClick"
          >
            <v-icon left>mdi-plus</v-icon>
            {{ $t(sharedMessages.addAction) }}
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

const handleAddClick = () => {
  emits('update:data', [...props.data, '']);
};

const handleDeleteClick = (index: number) => {
  const data = [...props.data];
  data.splice(index, 1);
  emits('update:data', data);
};

onMounted(() => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
<style scoped lang="scss">
.space:empty {
  width: 32px;
}
</style>
