<template>
  <v-form
    ref="form"
    class="sds-table-section2"
    :value="isValid"
    @input="updateIsValid"
  >
    <v-combobox
      :readonly="!isEditing"
      :items="signalWordsList"
      :value="signalWords"
      :rules="[hasNoNullTextArray, requiredSelection]"
      name="signalWords"
      chips
      label="注意喚起語"
      hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
      @change="updateSignalWords($event)"
    />
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import { signalWordsList } from '@/lib/formItem';
import { requiredSelection, hasNoNullTextArray } from '@/lib/rule';
import { VForm } from 'vuetify/lib/components';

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
