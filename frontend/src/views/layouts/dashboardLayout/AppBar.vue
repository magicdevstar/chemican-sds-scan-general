<template>
  <v-app-bar app class="top-bar wrap-container">
    <div class="d-flex justify-start align-center">
      <div class="pr-md-9">
        <router-link
          v-if="$vuetify.breakpoint.mdAndUp"
          :to="{ name: 'sdsList' }"
        >
          <img
            :src="logoUrl"
            :alt="$t(sharedMessages.logoAlt)"
            width="150"
            height="44"
          />
        </router-link>
        <router-link v-else :to="{ name: 'sdsList' }">
          <img
            :src="logoUrl"
            :alt="$t(sharedMessages.logoAlt)"
            width="150"
            height="44"
          />
        </router-link>
      </div>
      <v-tabs class="top-menu-tabs" color="#057857">
        <v-tab
          :to="{ name: 'sdsUpload' }"
          :disabled="!hasPermission(P.SDS_UPLOAD)"
          >{{ $t(m.sdsUpload) }}</v-tab
        >
        <v-tab :to="{ name: 'sdsList' }" exact>{{ $t(m.sdsList) }}</v-tab>
        <v-tab
          :to="{ name: 'sdsDynamicList', exact: false }"
          :disabled="!hasPermission(P.CHECK_LIST_READ)"
          >{{ $t(sharedMessages.checklist) }}</v-tab
        >
        <v-tab class="v-tab-end" :to="{ name: 'sdsError' }">{{
          $t(m.sdsError)
        }}</v-tab>
      </v-tabs>
    </div>

    <v-spacer></v-spacer>

    <DashboardMenu @logout="$emit('logout')" />
  </v-app-bar>
</template>

<script setup lang="ts">
import { computed } from 'vue';
import DashboardMenu from '@/views/layouts/dashboardLayout/DashboardMenu.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { store } from '@/store/index';
import { readUserLocale } from '@/store/main/getters';
const logoUrl = computed(() => {
  return readUserLocale(store) === 'ja-JP'
    ? '/img/top/logo.min.svg'
    : '/img/top/logo.en.min.svg';
});

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const m = defineMessages({
  sdsUpload: 'SDS登録',
  sdsList: 'SDS一覧',
  sdsError: '要確認SDS',
});
</script>
