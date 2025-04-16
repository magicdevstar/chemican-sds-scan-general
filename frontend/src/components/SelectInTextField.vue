<template>
  <div>
    <span v-if="props.label" class="subtitle-2">{{ props.label }}</span>
    <div class="select-wrap">
      <span class="select-label">{{
        props.placeholder || $t(sharedMessages.selectPlease)
      }}</span>
      <v-select
        :value="props.selectedValues"
        :items="filteredOptions"
        :item-disabled="disableItemHandler"
        item-text="title"
        multiple
        hide-details
        :no-data-text="
          props.noDataText || `${$t(m.noDataText, { label: $t(props.label) })}`
        "
        class="status-select"
        @input="emits('onChange', $event)"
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
    <div ref="chipAreaRef" class="mt-2 d-flex flex-wrap gap">
      <TextTruncatedChip
        v-for="item in selectedItems"
        :key="item.value"
        :text="item.title"
        :max-length="truncateMaxLength"
        :color="chipColorHandler ? chipColorHandler(item) : ''"
        :label="props.isChipItemLabelType"
        :disabled="disableItemHandler ? disableItemHandler(item) : undefined"
        @click:close="handleDeleteClick(item.value)"
      />
    </div>
  </div>
</template>

<script lang="ts" setup>
import TextTruncatedChip from '@/components/TextTruncatedChip.vue';
import {
  defineProps,
  defineEmits,
  ref,
  computed,
  onMounted,
  onUnmounted,
} from 'vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  noDataText: '{label}が見つかりませんでした。',
  searchPlaceholder: '{label}を検索',
});

type StateItem = { value: string | number; title: string };

const props = defineProps<{
  label?: string;
  placeholder?: string;
  textFieldPlaceholder?: string;
  noDataText?: string;
  options: StateItem[];
  selectedValues: string[] | number[];
  isChipItemLabelType?: boolean;
  chipColorHandler?: (item: StateItem) => string;
  disableItemHandler?: (item: StateItem) => boolean;
}>();

const searchKeyword = ref<string>('');

const chipAreaRef = ref<HTMLDivElement | null>(null);
const resizeObserver = ref<ResizeObserver | null>(null);
const truncateMaxLength = ref<number | undefined>(undefined);

const emits = defineEmits<{
  (e: 'onChange', value: string[] | number[]): void;
}>();

const filteredOptions = computed(() =>
  props.options.filter((item) =>
    item.title.toLowerCase().includes(searchKeyword.value.toLowerCase())
  )
);

const selectedItems = computed(() => {
  const alreadyIncludedValues = new Set<string | number>();
  return props.options.filter((option) => {
    const isSelected = props.selectedValues.some(
      (v: string | number) => v === option.value
    );
    const isDuplicate = alreadyIncludedValues.has(option.value);
    if (isSelected && !isDuplicate) {
      alreadyIncludedValues.add(option.value);
      return true;
    }
    return false;
  });
});

const handleDeleteClick = (value: string | number) => {
  // NOTES: expected string[] | number[] type but filter method returns (string | number)[] type so cast it
  const newValue = props.selectedValues.filter((v) => v !== value) as
    | string[]
    | number[];
  emits('onChange', newValue);
};

onMounted(() => {
  if (chipAreaRef.value) {
    resizeObserver.value = new ResizeObserver((entries) => {
      for (let entry of entries) {
        const width = entry.contentRect.width;
        const coef = width < 250 ? 1.2 : 1;
        truncateMaxLength.value = Math.trunc(width / (15 * coef)); // NOTE: 150pxより小さくなるにつれてレイアウトが崩れ始める
      }
    });
    resizeObserver.value.observe(chipAreaRef.value);
  }
});

onUnmounted(() => {
  if (resizeObserver.value) {
    resizeObserver.value.disconnect();
  }
});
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
.gap {
  gap: 8px;
}
</style>
