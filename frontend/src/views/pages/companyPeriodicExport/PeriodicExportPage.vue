<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-row align-center"></div>
    <div class="d-flex flex-column"></div>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { store } from '@/store/index';
import { readCompanyId } from '@/store/main/getters';
import { usePermissionComposable } from '@/composables/usePermission';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({});

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const dialog = ref<boolean>(false);
const isValidForm = ref<boolean>(false);

onMounted(async () => {});
</script>
