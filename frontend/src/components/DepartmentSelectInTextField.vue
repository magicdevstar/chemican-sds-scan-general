<template>
  <SelectInTextField
    :chip-color-handler="!disableChipHandler ? chipColorHandler : undefined"
    :disable-item-handler="
      !disableDisableItemHandler ? disableHandler : undefined
    "
    v-bind="$props"
    v-on="$listeners"
  />
</template>

<script lang="ts" setup>
import SelectInTextField from '@/components/SelectInTextField.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { defineEmits, defineProps } from 'vue';
import { useDepartmentComposable } from '@/composables/useDepartment';

type OptionItem = { value: string; title: string };

// wrapped SelectInTextField.vue component for handling department chip color and disable item
defineProps<{
  // same as SelectInTextFieldProps
  label?: string;
  placeholder?: string;
  textFieldPlaceholder?: string;
  noDataText?: string;
  isChipItemLabelType?: boolean;
  // override
  options: OptionItem[];
  selectedValues: string[];
  // additional
  disableChipHandler?: boolean;
  disableDisableItemHandler?: boolean;
}>();
defineEmits<{
  (e: 'handleInput', value: string[]): void;
  (e: 'handleRemove', value: string): void;
}>();

const { isOwnDepartment } = useDepartmentComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const chipColorHandler = (item: OptionItem) => {
  return isOwnDepartment(item.value) ? 'teal lighten-5' : '';
};

const disableHandler = (item: OptionItem) => {
  return (
    !isOwnDepartment(item.value) && !hasPermission(P.SDS_EDIT_OTHER_DEPARTMENT)
  );
};
</script>
