<template>
  <v-combobox
    ref="comboboxRef"
    :value="keywordList"
    class="custom-form-item"
    :label="$t(m.searchLabel)"
    :hint="$t(m.searchHint)"
    prepend-inner-icon="mdi-magnify"
    clearable
    multiple
    outlined
    dense
    chips
    small-chips
    deletable-chips
    :disabled="disabled"
    @change="updateKeywordList($event), change()"
  />
</template>

<script setup lang="ts">
import { defineMessages } from '@/lib/i18n';
import { ref } from 'vue';

const m = defineMessages({
  searchLabel:
    'SDS ID/ファイル名/製品名/化学物質名/CAS番号/法令名/細則名から検索できます',
  searchHint:
    'Enterキーを押して、キーワードを確定してください。キーワードは複数入力することができます。',
});

defineProps<{
  keywordList: string[];
  disabled?: boolean;
}>();

const comboboxRef = ref();
defineExpose({ comboboxRef });

const emits = defineEmits<{
  (e: 'update:keywordList', data: string[]): void;
  (e: 'change'): void;
}>();

const updateKeywordList = (e: string[]): void => {
  emits('update:keywordList', e);
};

const change = (): void => {
  emits('change');
};
</script>
