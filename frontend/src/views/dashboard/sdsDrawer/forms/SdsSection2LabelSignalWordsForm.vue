<template>
  <v-form
    ref="form"
    class="sds-table-section2"
    :value="isValid"
    @input="updateIsValid"
  >
    <v-combobox
      :readonly="!isEditing"
      :items="getSignalWordsList()"
      :value="signalWords"
      :rules="[hasNoNullTextArray, requiredSelection]"
      name="signalWords"
      chips
      :label="$t(m.attentionLabel)"
      :hint="$t(sharedMessages.selectionHint)"
      @change="updateSignalWords($event)"
    />
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';

import { FormItem } from '@/interfaces/lib/model';
import { getSignalWordsList } from '@/lib/formItem';
import { requiredSelection, hasNoNullTextArray } from '@/lib/rule';
import { VForm } from 'vuetify/lib/components';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  attentionLabel: '注意喚起語',
});

defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  isValid: {
    type: Boolean,
    default: false,
  },
  signalWords: {
    type: String,
    required: true,
  },
});

const form = ref<InstanceType<typeof VForm> | null>(null);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:signalWords', data: string): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateSignalWords = (e: string | FormItem) => {
  if (typeof e == 'string') {
    emits('update:signalWords', e);
  } else if (e?.value) {
    emits('update:signalWords', String(e.value));
  } else {
    emits('update:signalWords', '');
  }
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
