<template>
  <v-container fluid class="mx-auto mt-10" style="max-width: 1000px;">
    <v-tabs v-model="tab" background-color="transparent">
      <v-tab>{{ $t(sharedMessages.revisionStatus) }}</v-tab>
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

import sharedMessages from '@/lib/shared-messages';
import CompanySdsExpirationForm from '@/views/pages/companySettings/CompanySdsExpirationForm.vue';

const tab = ref(0);

</script>

<style scoped>

.v-tabs {
  border-bottom: 1px solid #E0E0E0;
}

.v-tabs-items {
  background: transparent;
}

.theme--light.v-tabs>.v-tabs-bar {
  margin-bottom: 50px;
}

.v-tab--active {
  font-weight: bold !important;
}

</style>
