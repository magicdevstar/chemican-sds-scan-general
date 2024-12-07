<template>
  <div>
    <span class="subtitle-2">{{ props.label }}</span>
    <div class="select-wrap">
      <span class="select-label">{{
        props.placeholder || '選択してください'
      }}</span>
      <v-select
        :value="props.selectValue"
        :items="filteredOptions"
        item-text="title"
        multiple
        hide-details
        :no-data-text="
          props.noDataText || `${props.label}が見つかりませんでした。`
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
            :placeholder="props.textFieldPlaceholder || `${props.label}を検索`"
          />
        </template>
      </v-select>
    </div>
    <div v-if="props.currentFilteredItems?.length">
      <v-chip
        v-for="item in props.currentFilteredItems"
        :key="item.value"
        close
        small
        class="mt-2 mr-2"
        @click:close="emits('handleRemove', item.value)"
      >
        {{ item.title }}
      </v-chip>
    </div>
  </div>
</template>

<script lang="ts" setup>
import { defineProps, defineEmits, ref, computed } from 'vue';

type StateList = { value: string; title: string }[];

const props = defineProps<{
  label?: string;
  placeholder?: string;
  textFieldPlaceholder?: string;
  noDataText?: string;
  selectList: StateList;
  selectValue: string[];
  currentFilteredItems?: StateList;
  addClass?: string;
}>();

const searchKeyword = ref<string>('');

const emits = defineEmits<{
  (e: 'handleInput', value: string[]): void;
  (e: 'handleRemove', value: string): void;
}>();

const filteredOptions = computed(() =>
  props.selectList.filter((item) =>
    item.title.toLowerCase().includes(searchKeyword.value.toLowerCase())
  )
);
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
