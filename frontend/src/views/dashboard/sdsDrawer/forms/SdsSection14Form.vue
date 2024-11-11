<template>
  <v-form ref="form" v-model="isValid" @input="updateIsValid">
    <v-combobox
      :readonly="!isEditing"
      :rules="[
        hasNoNullText,
        requiredSelection,
        isNumberAndAlphabetsAndHyphenArray,
      ]"
      :items="textFormList"
      :value="unNumberValue"
      name="name"
      :label="$t(sharedMessages.unNumberLabel)"
      type="text"
      :hint="$t(m.hint)"
      multiple
      @change="updateUnNumber"
    >
      <template #selection="{ attrs, item, parent, selected }">
        <v-chip
          v-bind="attrs"
          :input-value="selected"
          small
          :close="isEditing"
          :readonly="!isEditing"
          @click:close="parent.selectItem(item)"
        >
          <span class="pr-2">
            {{ item }}
          </span>
        </v-chip>
      </template>
    </v-combobox>
  </v-form>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue';
import { defineMessages } from '@/lib/i18n';

import {
  hasNoNullText,
  requiredSelection,
  isNumberAndAlphabetsAndHyphenArray,
} from '@/lib/rule';
import { textFormList } from '@/lib/formItem';
import { FormItem } from '@/interfaces/lib/model';
import { VForm } from 'vuetify/lib/components';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  hint: '入力後にEnterキーを押すと複数の値を入力できます',
});

const props = defineProps({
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

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const unNumberValue = computed(() => {
  return props.unNumber.split('|').filter((x) => x !== '');
});

const updateUnNumber = (e: Array<string | FormItem>) => {
  const data = e.map((item) => {
    if (typeof item == 'string') {
      return item;
    } else {
      return item.value;
    }
  });

  emits('update:unNumber', data.join('|'));
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
