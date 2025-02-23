<template>
  <SelectInTextField
    :chip-color-handler="chipColorHandler"
    v-bind="$props"
    v-on="$listeners"
  />
</template>

<script lang="ts" setup>
import SelectInTextField from '@/components/SelectInTextField.vue';
import { defineEmits, defineProps } from 'vue';
import { useDepartmentComposable } from '@/composables/useDepartment';

type StateItem = { value: string; title: string };

// Same as SelectInTextField.vue except chipColorHandler
defineProps<{
  label?: string;
  placeholder?: string;
  textFieldPlaceholder?: string;
  noDataText?: string;
  selectList: StateItem[];
  selectValue: string[];
  currentFilteredItems?: StateItem[];
  isDisabledDependingRole?: boolean;
  isChipItemLabelType?: boolean;
}>();
defineEmits<{
  (e: 'handleInput', value: string[]): void;
  (e: 'handleRemove', value: string): void;
}>();

const { isOwnDepartment } = useDepartmentComposable();

const chipColorHandler = (item: StateItem) => {
  return isOwnDepartment(item.value) ? 'teal lighten-5' : '';
};
</script>
