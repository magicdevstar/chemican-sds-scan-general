<template>
  <v-combobox
    :value="keywordList"
    class="custom-form-item"
    label="SDS ID/ファイル名/製品名/化学物質名/CAS番号/法令名/細則名から検索できます"
    hint="Enterキーを押して、キーワードを確定してください。キーワードは複数入力することができます。"
    prepend-inner-icon="mdi-magnify"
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
defineProps<{
  keywordList: string[];
  disabled?: boolean;
}>();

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
