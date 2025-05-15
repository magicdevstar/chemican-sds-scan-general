<template>
  <div>
    <a :href="serviceHelpUrl" target="_blank">
      <div class="right-menu text-caption">
        {{ $t(sharedMessages.usageGuide) }}
      </div>
    </a>
    <a :href="contactPageUrl" target="_blank">
      <div class="right-menu text-caption">
        {{ $t(sharedMessages.contactUs) }}
      </div>
    </a>
    <v-menu offset-y>
      <template #activator="{ on, attrs }">
        <v-btn icon v-bind="attrs" v-on="on">
          <v-icon>mdi-translate</v-icon>
        </v-btn>
      </template>
      <v-list>
        <v-list-item link @click="changeLocale('ja-JP')">
          <v-list-item-title>日本語</v-list-item-title>
        </v-list-item>
        <v-list-item link @click="changeLocale('en-US')">
          <v-list-item-title>English</v-list-item-title>
        </v-list-item>
      </v-list>
    </v-menu>
    <div class="right-menu">
      <v-menu offset-y absolute>
        <template #activator="{ attrs, on }">
          <v-btn icon v-bind="attrs" data-cy="user-menu-button" v-on="on">
            <v-icon>mdi-cog-outline</v-icon>
          </v-btn>
        </template>
        <v-list>
          <template v-for="page in pages">
            <v-list-item
              v-if="!page.requiredActiveFeature"
              :key="page.to.name"
              :to="page.to"
              :exact="page.exact"
              :disabled="page.disabled"
            >
              <v-list-item-title>{{ $t(page.title) }}</v-list-item-title>
            </v-list-item>
            <v-list-item
              v-else-if="isFeatureActive(page.requiredActiveFeature)"
              :key="page.to.name"
              :to="page.to"
              :exact="page.exact"
              :disabled="page.disabled"
            >
              <v-list-item-title>{{ $t(page.title) }}</v-list-item-title>
            </v-list-item>
            <v-tooltip
              v-else-if="page.paidPlanName"
              :key="page.to.name"
              bottom
              close-delay="1000"
            >
              <template #activator="tooltipActivator">
                <span
                  v-bind="{ ...tooltipActivator.attrs }"
                  v-on="{ ...tooltipActivator.on }"
                >
                  <v-list-item disabled>
                    <v-list-item-title>{{ $t(page.title) }}</v-list-item-title>
                  </v-list-item>
                </span>
              </template>
              <div class="text-pre-line">
                {{ generateInactiveMessage($tc(page.paidPlanName)) }}
              </div>
            </v-tooltip>
          </template>
          <v-list-item link @click="$emit('logout')">
            <v-list-item-title>{{ $t(m.logout) }}</v-list-item-title>
          </v-list-item>
        </v-list>
      </v-menu>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { store } from '@/store/index';
import { dispatchSetUserLocale } from '@/store/main/actionsMain';
import { computed } from 'vue';
import { i18n } from '@/plugins/vue-i18n';
import { useUserComposable } from '@/composables/useUser';
import { RoleId } from '@/lib/enum';

const changeLocale = (locale: string) => {
  dispatchSetUserLocale(store, locale);
};

const m = defineMessages({
  logout: 'ログアウト',
  companySettings: '管理者用設定',
  companyPage: '企業ページ',
  security: 'セキュリティ設定',
  departments: '部署一覧',
  users: 'ユーザー一覧',
  userPage: 'ユーザーページ',
  periodicExport: '定期エクスポート設定',
  enhancedSecurity: 'セキュリティ強化',
  exportOption: '定期エクスポートオプション',
});

const serviceHelpUrl = process.env.VUE_APP_SERVICE_HELP_DOCUMENT;
// ロケールに基づいて問い合わせページURLを設定
const contactPageUrl = computed(() => {
  return i18n.locale === 'ja-JP'
    ? process.env.VUE_APP_CONTACT_PAGE
    : process.env.VUE_APP_CONTACT_PAGE_EN;
});

const { isFeatureActive, COMPANY_FEATURES, generateInactiveMessage } =
  useCompanyFeatureComposable();
const { user } = useUserComposable();

type Page = {
  title: string;
  to: { name: string };
  exact: boolean;
  disabled: boolean;
  requiredActiveFeature?: (typeof COMPANY_FEATURES)[keyof typeof COMPANY_FEATURES];
  paidPlanName?: string;
};
const pages: Page[] = [
  {
    title: m.companyPage,
    to: { name: 'company' },
    exact: true,
    disabled: false,
  },
  {
    title: m.companySettings,
    to: { name : 'companySettings' },
    exact: true,
    disabled: false,
  },
  {
    title: m.security,
    to: { name: 'ipAddressRestriction' },
    exact: true,
    disabled: user.role_id !== RoleId.USER_ADMIN.value,
    requiredActiveFeature: COMPANY_FEATURES.MANAGE_IP_ADDRESS,
    paidPlanName: m.enhancedSecurity,
  },
  {
    title: m.departments,
    to: { name: 'companyDepartments' },
    exact: true,
    disabled: false,
  },
  {
    title: m.users,
    to: { name: 'companyUsers' },
    exact: true,
    disabled: false,
  },
  {
    title: m.userPage,
    to: { name: 'user' },
    exact: true,
    disabled: false,
  },
  {
    title: sharedMessages.tagListLink,
    to: { name: 'companyTags' },
    exact: true,
    disabled: false,
  },
  {
    title: m.periodicExport,
    to: { name: 'companyPeriodicExport' },
    exact: true,
    disabled: false,
    requiredActiveFeature: COMPANY_FEATURES.MANAGE_PERIODIC_EXPORT,
    paidPlanName: m.exportOption,
  },
];
</script>

<style lang="scss" scoped>
.right-menu {
  display: inline-block;
  margin-right: 15px;
}
</style>
