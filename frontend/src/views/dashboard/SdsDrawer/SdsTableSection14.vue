<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr>
        <td class="content-item-title col-4">UN番号</td>
        <td>
          <SdsSection14Form
            :is-valid.sync="isValid"
            :is-editing="isEditing"
            :un-number="unNumber"
            @update:unNumber="updateUnNumber"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';

import SdsSection14Form from '@/views/dashboard/sdsDrawer/forms/SdsSection14Form.vue';
import { VForm } from 'vuetify/lib/components';

defineProps({
  unNumber: {
    type: String,
    required: true,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const form = ref<InstanceType<typeof VForm> | null>(null);
const isValid = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:unNumber', data: string): void;
}>();

const updateUnNumber = (e: string) => {
  emits('update:unNumber', e);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
