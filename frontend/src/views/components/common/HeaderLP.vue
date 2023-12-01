<template>
  <header class="general-header">
    <div class="general-header--wrap">
      <router-link to="/" class="general-header--logo"
        ><template v-if="$i18n.locale === 'ja'"
          ><img
            src="/img/logo.min.svg"
            alt="ケミカン - SDSを正確にデータ化"
            width="190"
            height="56"
        /></template>
        <template v-else
          ><img
            src="/img/logo.en.png"
            alt="Chemical - Accurate SDS Data"
            width="190"
            height="56"
        /></template>
      </router-link>
      <ul class="general-header--navi">
        <li>
          <router-link :to="{ name: 'top', hash: '#s03' }">{{
            $t('header.features')
          }}</router-link>
        </li>
        <li>
          <router-link :to="{ name: 'top', hash: '#s05' }">{{
            $t('header.pricing')
          }}</router-link>
        </li>
        <li>
          <a href="https://chemican.net/" target="_blank">{{
            $t('header.company')
          }}</a>
        </li>
        <li v-if="$i18n.locale === 'ja'">
          <router-link to="/login">{{ $t('header.login') }}</router-link>
        </li>
        <li>
          <v-menu class="change-locale-wrap" offset-y>
            <template v-slot:activator="{ on, attrs }">
              <div class="change-locale-btn" v-bind="attrs" v-on="on">
                {{ $t('header.language') }}
                <v-icon right>mdi-chevron-down</v-icon>
              </div>
            </template>
            <v-list style="cursor: pointer">
              <v-list-item>
                <v-list-item-title @click="changeLocale('ja')">{{
                  $t('header.japanese')
                }}</v-list-item-title>
              </v-list-item>
              <v-list-item>
                <v-list-item-title @click="changeLocale('en')">{{
                  $t('header.english')
                }}</v-list-item-title>
              </v-list-item>
            </v-list>
          </v-menu>
        </li>
        <li>
          <!-- 日本語の時だけ表示 -->
          <template v-if="$i18n.locale === 'ja'">
            <router-link to="signup" class="button">{{
              $t('header.register')
            }}</router-link>
          </template>
          <!-- その他の言語で表示 -->
          <template v-else>
            <li>
              <router-link to="/en/contact" class="button">{{
                $t('header.contact')
              }}</router-link>
            </li>
          </template>
        </li>
      </ul>
    </div>
  </header>
</template>

<script setup lang="ts">
import { checkRevision } from '@/revision_check';
import { onMounted } from 'vue';
import { store } from '@/store/index';
import { dispatchSetUserLocale } from '@/store/main/actionsMain';

const changeLocale = (locale: string) => {
  dispatchSetUserLocale(store, locale);
};

onMounted(async () => {
  const params = new URLSearchParams(location.href.split('?')[1]);
  const lang = params.get('lang');

  if (lang === 'en') {
    changeLocale('en');
  }

  const env = process.env.VUE_APP_ENV;
  if (env === 'production') {
    try {
      await checkRevision();
    } catch (error) {
      console.error('Error checking revision:', error);
    }
  }
});
</script>

<style lang="scss" scoped>
.change-locale-wrap {
  cursor: pointer;
}
.change-locale-btn {
  color: #057857;
  cursor: pointer;
}
</style>
