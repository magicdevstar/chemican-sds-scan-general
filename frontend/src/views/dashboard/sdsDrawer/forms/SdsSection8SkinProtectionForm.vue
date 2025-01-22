<template>
  <v-form ref="form" :value="isValid" @input="updateIsValid">
    <v-combobox
      :items="getSkinProtectionList()"
      :value="skinProtection"
      :rules="[hasNoNullText, required]"
      :readonly="!isEditing"
      name="skinProtection"
      :label="$t(sharedMessages.skinProtection)"
      :hint="$t(sharedMessages.selectionHint)"
      @change="updateSkinProtection"
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';

import { getSkinProtectionList } from '@/lib/formItem';
import { required, hasNoNullText } from '@/lib/rule';
import { FormItem } from '@/interfaces/lib/model';
import { VForm } from 'vuetify/lib/components';
import sharedMessages from '@/lib/shared-messages';

const props = defineProps({
  skinProtection: {
    type: String,
    required: true,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
  isValid: {
    type: Boolean,
    default: false,
  },
});

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:skinProtection', data: string): void;
}>();

const form = ref<InstanceType<typeof VForm> | null>(null);

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateSkinProtection = (e: string | FormItem) => {
  let data = '';
  if (e == null) {
    data = '-';
  } else if (typeof e == 'string') {
    data = e;
  } else if (e?.text) {
    data = e.text;
  } else {
    data = '-';
  }
  emits('update:skinProtection', data);
};

console.log({
  skinProtectionList: getSkinProtectionList(),
  skinProtection: props.skinProtection,
});

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
