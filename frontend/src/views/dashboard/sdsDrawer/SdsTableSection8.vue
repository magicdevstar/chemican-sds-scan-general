<template>
  <v-simple-table class="pl-5 pr-5 pb-5" style="position: relative">
    <v-overlay absolute :value="!!section8.deleted_at" opacity="0.2"
      >削除するアイテム</v-overlay
    >
    <tbody>
      <tr>
        <td v-if="isEditing" class="col-1"></td>
        <td class="content-item-title col-4">皮膚の保護具</td>
        <td>
          <SdsSection8SkinProtectionForm
            :is-editing="isEditing"
            :is-valid="isValid"
            :skin-protection="section8.skin_protection"
            @update:isValid="updateIsValid"
            @update:skinProtection="updateSkinProtection"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { PropType, ref, onMounted } from 'vue';

import SdsSection8SkinProtectionForm from '@/views/dashboard/sdsDrawer/forms/SdsSection8SkinProtectionForm.vue';
import { SdsSection8 } from '@/interfaces/model/general/sds';
import { VForm } from 'vuetify/lib/components';

const props = defineProps({
  section8: {
    type: Object as PropType<SdsSection8>,
    required: true,
    default: () => ({}),
  },
  isValid: {
    type: Boolean,
    default: false,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:section8', data: SdsSection8): void;
}>();

const form = ref<InstanceType<typeof VForm> | null>(null);

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateSkinProtection = (e: string) => {
  const data = { ...props.section8 };
  data.skin_protection = e;

  emits('update:section8', data);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
