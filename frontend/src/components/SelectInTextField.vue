<template>
  <div>
    <span v-if="props.label" class="subtitle-2">{{ props.label }}</span>
    <div class="select-wrap">
      <span class="select-label">{{
        props.placeholder || $t(sharedMessages.selectPlease)
      }}</span>
      <v-select
        :value="props.selectValue"
        :items="filteredOptions"
        :item-disabled="
          props.isDisabledDependingRole ? handleItemDisabled : undefined
        "
        item-text="title"
        multiple
        hide-details
        :no-data-text="
          props.noDataText || `${$t(m.noDataText, { label: $t(props.label) })}`
        "
        class="status-select"
        @input="emits('handleInput', $event)"
      >
        <template #prepend-item>
          <v-text-field
            v-model="searchKeyword"
            prepend-inner-icon="mdi-magnify"
            outlined
            hide-details
            class="mr-2 ml-2"
            dense
            :placeholder="
              props.textFieldPlaceholder ||
              $t(m.searchPlaceholder, { label: $t(props.label) })
            "
          />
        </template>
      </v-select>
    </div>
    <v-chip
      v-for="item in currentFilteredItems"
      :key="item.value"
      close
      small
      class="mt-2 mr-2"
      :color="
        props.isChipColorOwnTypeHighlight && isOwnDepartment(item.value)
          ? 'teal lighten-5'
          : ''
      "
      :label="props.isChipItemLabelType"
      :disabled="
        props.isDisabledDependingRole ? handleItemDisabled(item) : undefined
      "
      @click:close="emits('handleRemove', item.value)"
    >
      {{ item.title }}
    </v-chip>
  </div>
</template>

<script lang="ts" setup>
import { defineProps, defineEmits, ref, computed } from 'vue';
import { useDepartmentComposable } from '@/composables/useDepartment';
import { usePermissionComposable } from '@/composables/usePermission';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  noDataText: '{label}が見つかりませんでした。',
  searchPlaceholder: '{label}を検索',
});

type StateItem = { value: string; title: string };

const props = defineProps<{
  label?: string;
  placeholder?: string;
  textFieldPlaceholder?: string;
  noDataText?: string;
  selectList: StateItem[];
  selectValue: string[];
  currentFilteredItems?: StateItem[];
  isDisabledDependingRole?: boolean;
  isChipItemLabelType?: boolean;
  isChipColorOwnTypeHighlight?: boolean;
}>();

const searchKeyword = ref<string>('');
const { isOwnDepartment } = useDepartmentComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const emits = defineEmits<{
  (e: 'handleInput', value: string[]): void;
  (e: 'handleRemove', value: string): void;
}>();

const filteredOptions = computed(() =>
  props.selectList.filter((item) =>
    item.title.toLowerCase().includes(searchKeyword.value.toLowerCase())
  )
);

const handleItemDisabled = (item: StateItem) =>
  !isOwnDepartment(item.value) && !hasPermission(P.SDS_EDIT_OTHER_DEPARTMENT);
</script>

<style scoped lang="scss">
.status-select {
  ::v-deep .v-text-field__details,
  ::v-deep .v-select__selections .v-select__selection {
    display: none;
  }
}
.select-wrap {
  position: relative;

  .select-label {
    color: #616161;
    position: absolute;
    top: 16px;
    font-size: 16px;
  }
}
</style>
