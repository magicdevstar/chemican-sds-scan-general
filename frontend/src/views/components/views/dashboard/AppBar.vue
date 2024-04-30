<template>
  <v-app-bar app class="top-bar wrap-container">
    <div class="d-flex justify-start align-center">
      <div class="pr-md-9">
        <router-link
          v-if="$vuetify.breakpoint.mdAndUp"
          :to="{ name: 'sdsList' }"
        >
          <img
            src="/img/top/logo.min.svg"
            alt="ケミカン - SDSを正確にデータ化"
            width="150"
            height="44"
          />
        </router-link>
        <router-link v-else :to="{ name: 'sdsList' }">
          <img
            src="/img/top/logo.min.svg"
            alt="ケミカン - SDSを正確にデータ化"
            width="150"
            height="44"
          />
        </router-link>
      </div>
      <v-tabs class="top-menu-tabs" color="#057857">
        <v-tab
          :to="{ name: 'sdsUpload' }"
          :disabled="!hasPermission(P.SDS_UPLOAD)"
          >SDS登録</v-tab
        >
        <v-tab :to="{ name: 'sdsList' }">SDS一覧</v-tab>
        <v-tab
          :to="{ name: 'sdsDynamicList', exact: false }"
          :disabled="!hasPermission(P.CHECK_LIST_READ)"
          >チェックリスト</v-tab
        >
        <v-tab class="v-tab-end" :to="{ name: 'sdsError' }">分析不可SDS</v-tab>
      </v-tabs>
    </div>

    <v-spacer></v-spacer>

    <DashboardMenu @logout="$emit('logout')" />
  </v-app-bar>
</template>

<script setup lang="ts">
import { checkRevision } from '@/revision_check';
import router from '@/router';
import DashboardMenu from '@/views/components/common/DashboardMenu.vue';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { onMounted } from 'vue';

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

onMounted(async () => {
  const env = process.env.VUE_APP_ENV;
  if (env === 'production') {
    try {
      await checkRevision();
    } catch (error) {
      console.error('Error checking revision:', error);
      router.push({ name: 'login' });
    }
  }
});
</script>
