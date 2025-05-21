<template>
  <v-container fluid class="mx-auto mt-10" style="max-width: 1000px">
    <v-tabs v-model="tab" background-color="transparent">
      <v-tab>{{ $t(m.revisionStatusSettings) }}</v-tab>
    </v-tabs>
    <v-tabs-items v-model="tab">
      <v-tab-item>
        <CompanySdsExpirationForm />
      </v-tab-item>
    </v-tabs-items>
  </v-container>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import { defineMessages } from '@/lib/i18n';
import CompanySdsExpirationForm from '@/views/pages/companySettings/CompanySdsExpirationForm.vue';

const m = defineMessages({
  revisionStatusSettings: '改訂ステータス設定',
});

const tab = ref(0);
</script>

<style scoped>
.v-tabs {
  border-bottom: 1px solid #e0e0e0;
}

.v-tabs-items {
  background: transparent !important;
}

.theme--light.v-tabs > .v-tabs-bar {
  margin-bottom: 50px;
}

.v-tab--active {
  font-weight: bold !important;
}
</style>
