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
        <v-tab :to="{ name: 'sdsError' }">分析不可SDS</v-tab>
        <v-dialog :value="exportDialog" width="500" :retain-focus="false">
          <template #activator="dialogActivator">
            <v-tab
              v-click-outside="closeDialog"
              v-bind="{ ...dialogActivator.attrs }"
              :disabled="!hasPermission(P.SDS_EXPORT)"
              v-on="{ ...dialogActivator.on }"
              @click="openDialog"
            >
              エクスポート
            </v-tab>
          </template>

          <v-card :loading="isExporting">
            <template slot="progress">
              <v-progress-linear
                color="primary"
                height="10"
                indeterminate
              ></v-progress-linear>
            </template>
            <v-card-title class="text-h5 lighten-2">
              分析済みのデータをエクスポートしますか？
            </v-card-title>

            <v-card-text>
              「エクスポートする」をクリックすると、ご自身のメールアドレスにファイルダウンロードURLが記載されたメールが送信されます。<br />
              <br />
              ステータスが「分析完了」「編集中」「完了」のみデータがエクスポートされます。(分析中のデータはエクスポートされません)<br />
              <br />
              ※データ出力には最大で60分程度かかる可能性があります。
            </v-card-text>

            <v-divider></v-divider>

            <v-card-actions>
              <v-spacer></v-spacer>
              <v-btn
                color="cancel"
                text
                :disabled="isExporting"
                @click="closeDialog"
              >
                キャンセル
              </v-btn>
              <v-btn
                color="primary"
                text
                :disabled="isExporting"
                @click="exportToExcel"
              >
                エクスポートする
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-dialog>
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

defineProps({
  isExporting: {
    type: Boolean,
    default: false,
  },
  exportDialog: {
    type: Boolean,
    default: false,
  },
});

const openDialog = (): void => {
  emits('update:exportDialog', true);
};

const closeDialog = (): void => {
  emits('update:exportDialog', false);
};

const emits = defineEmits<{
  (e: 'exportToExcel'): void;
  (e: 'logout'): void;
  (e: 'update:exportDialog', exportDialog: boolean): void;
}>();

const exportToExcel = (): void => {
  emits('exportToExcel');

  return;
};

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
