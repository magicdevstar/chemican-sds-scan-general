<template>
  <v-form
    ref="formSection9"
    class="flex-table-container"
    :value="isValid"
    @input="updateIsValid"
  >
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col cols="12">
          <v-combobox
            :rules="[required]"
            :items="textFormList"
            :value="condition"
            :readonly="!isEditing"
            name="condition"
            hide-selected
            label="外観 / Appearance"
            type="text"
            outlined
            hint="Enterで入力項目を確定"
            class="sds-input"
            @change="updateCondition"
          />
          <v-combobox
            :rules="[required]"
            :items="textFormList"
            :value="physicalCondition"
            :readonly="!isEditing"
            outlined
            name="physicalState"
            label="物理的状態 / Physical State"
            hint="Enterで入力項目を確定"
            type="text"
            @change="updatePhysicalCondition"
          />
          <v-combobox
            :rules="[required]"
            :readonly="!isEditing"
            :items="textFormList"
            :value="form"
            outlined
            hint="Enterで入力項目を確定"
            label="形状・性状 / Form"
            @change="updateForm"
          />
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';

import { textFormList } from '@/lib/formItem';
import { required } from '@/lib/rule';
import { FormItem } from '@/interfaces/lib/model';

defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  isValid: {
    type: Boolean,
    default: false,
  },
  condition: {
    type: String,
    required: true,
  },
  physicalCondition: {
    type: String,
    required: true,
  },
  form: {
    type: String,
    required: true,
  },
});

const formSection9 = ref<string>('');

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:condition', data: string): void;
  (e: 'update:physicalCondition', data: string): void;
  (e: 'update:form', data: string): void;
}>();

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateCondition = (e: string | FormItem): void => {
  emits('update:condition', e.value ?? e);
};

const updatePhysicalCondition = (e: string | FormItem): void => {
  emits('update:physicalCondition', e.value ?? e);
};

const updateForm = (e: string | FormItem): void => {
  emits('update:form', e.value ?? e);
};

onMounted((): void => {
  if (formSection9.value) {
    formSection9.value.validate();
  }
});
</script>
<style scoped>
.text-field-input-right >>> input {
  text-align: right;
}
</style>
