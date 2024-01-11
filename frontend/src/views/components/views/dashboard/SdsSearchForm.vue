<template>
  <v-combobox
    :value="keyword"
    class="custom-form-item"
    label="ファイル名/製品名/化学物質名/CAS番号/法令名/細則名から検索できます"
    hint="Enterキーを押して、キーワードを確定してください。キーワードは複数入力することができます"
    prepend-inner-icon="mdi-magnify"
    single-line
    outlined
    dense
    :disabled="disabled"
    @change="updateKeywordList($event), change()"
  />
</template>

<script setup lang="ts">
defineProps({
  keyword: {
    type: String,
    required: true,
  },
  disabled: {
    type: Boolean,
    default: false,
  },
});

const emits = defineEmits<{
  (e: 'update:keyword', data: string): void;
  (e: 'change'): void;
}>();

const updateKeywordList = (e: string): void => {
  emits('update:keyword', e);
};

const change = (): void => {
  emits('change');
};
</script>
