<template>
  <div>
    <a :href="serviceHelpUrl" target="_blank"
      ><div class="right-menu text-caption">使い方ガイド</div></a
    >
    <a :href="contactPageUrl" target="_blank"
      ><div class="right-menu text-caption">お問い合わせ</div></a
    >
    <div class="right-menu">
      <v-menu offset-y absolute>
        <template #activator="{ attrs, on }">
          <v-btn icon v-bind="attrs" v-on="on">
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
              <v-list-item-title>{{ page.title }}</v-list-item-title>
            </v-list-item>
            <v-list-item
              v-else-if="isFeatureActive(page.requiredActiveFeature)"
              :key="page.to.name"
              :to="page.to"
              :exact="page.exact"
            >
              <v-list-item-title>{{ page.title }}</v-list-item-title>
            </v-list-item>
            <v-tooltip v-else :key="page.to.name" bottom close-delay="1000">
              <template #activator="tooltipActivator">
                <span
                  v-bind="{ ...tooltipActivator.attrs }"
                  v-on="{ ...tooltipActivator.on }"
                >
                  <v-list-item disabled>
                    <v-list-item-title>{{ page.title }}</v-list-item-title>
                  </v-list-item>
                </span>
              </template>
              <div class="text-pre-line">
                {{ generateInactiveMessage('セキュリティ強化') }}
                <copy-button
                  text="メールアドレスをコピー"
                  copy-value="chemican-sales@chemican.net"
                />
              </div>
            </v-tooltip>
          </template>
          <v-list-item link @click="$emit('logout')">
            <v-list-item-title>ログアウト</v-list-item-title>
          </v-list-item>
        </v-list>
      </v-menu>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import CopyButton from '@/views/dashboard/CopyButton.vue';

const serviceHelpUrl = process.env.VUE_APP_SERVICE_HELP_DOCUMENT;
const contactPageUrl = process.env.VUE_APP_CONTACT_PAGE;

const { isFeatureActive, COMPANY_FEATURES, generateInactiveMessage } =
  useCompanyFeatureComposable();

type Page = {
  title: string;
  to: { name: string };
  exact: boolean;
  disabled: boolean;
  requiredActiveFeature?: (typeof COMPANY_FEATURES)[keyof typeof COMPANY_FEATURES];
};
const pages: Page[] = [
  {
    title: '企業ページ',
    to: { name: 'company' },
    exact: true,
    disabled: false,
  },
  {
    title: 'ホワイトリストIP一覧',
    to: { name: 'companyWhitelistIps' },
    exact: true,
    disabled: false,
    requiredActiveFeature: COMPANY_FEATURES.MANAGE_IP_ADDRESS,
  },
  {
    title: '部署一覧',
    to: { name: 'companyDepartments' },
    exact: true,
    disabled: false,
  },
  {
    title: 'ユーザー一覧',
    to: { name: 'companyUsers' },
    exact: true,
    disabled: false,
  },
  {
    title: 'ユーザーページ',
    to: { name: 'user' },
    exact: true,
    disabled: false,
  },
  {
    title: 'タグ一覧',
    to: { name: 'companyTags' },
    exact: true,
    disabled: false,
  },
];
</script>

<style lang="scss" scoped>
.right-menu {
  display: inline-block;
  margin-right: 15px;
}
</style>
