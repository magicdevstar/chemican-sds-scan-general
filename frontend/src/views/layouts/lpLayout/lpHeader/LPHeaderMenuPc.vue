<template>
  <nav class="navigation">
    <ul class="link-list">
      <li class="link">
        <router-link :to="{ name: 'top', hash: '' }">
          {{ $t(m.top) }}
        </router-link>
      </li>
      <li class="link">
        <router-link :to="{ name: 'top', hash: '#s03' }">{{
          $t(sharedMessages.features)
        }}</router-link>
      </li>
      <li class="link">
        <router-link :to="{ name: 'top', hash: '#s05' }">{{
          $t(sharedMessages.pricing)
        }}</router-link>
      </li>
      <li class="link">
        <router-link :to="{ name: 'corporate' }">{{
          $t(sharedMessages.company)
        }}</router-link>
      </li>
      <v-menu offset-y>
        <template #activator="{ on, attrs }">
          <v-btn class="change-locale-btn" icon v-bind="attrs" v-on="on">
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
      <ul class="button-wrapper">
        <li class="link">
          <router-link to="/login" class="button button_line">{{
            $t(sharedMessages.login)
          }}</router-link>
        </li>
        <li class="link">
          <!-- 日本語の時だけ表示 -->

          <template v-if="$i18n.locale === 'ja-JP'">
            <a :href="chemicanUrl + '/signup'" class="button">{{
              $t(sharedMessages.register)
            }}</a>
          </template>
          <!-- その他の言語で表示 -->

          <template v-else>
            <a
              href="https://chemican.com/contact"
              target="_blank"
              class="button"
            >
              {{ $t(sharedMessages.contactUs) }}
            </a>
          </template>
        </li>
      </ul>
    </ul>
  </nav>
</template>

<script setup lang="ts">
import sharedMessages from '@/lib/shared-messages';
import { defineMessages } from '@/lib/i18n';
import { store } from '@/store/index';
import { dispatchSetUserLocale } from '@/store/main/actionsMain';

const changeLocale = (locale: string) => {
  dispatchSetUserLocale(store, locale);
};

const m = defineMessages({
  top: 'トップ',
});

const chemicanUrl = process.env.VUE_APP_CHEMICAN_URL;
</script>

<style lang="scss" scoped>
.navigation {
  justify-self: right;
  align-self: center;
}

.link-list {
  display: grid;
  align-items: center;
  grid-auto-flow: column;
  gap: 0 48px;
}

.link {
  font-weight: 700;
  font-size: 16px;
  line-height: 143.75%;
}

.link a {
  text-decoration: none;
}

.button-wrapper {
  display: grid;
  grid-auto-flow: column;
  gap: 0 24px;
  padding: 0;
}

.button {
  padding: 12px 20px;
  height: 44px;
  font-size: 14px;
  line-height: 20px;
  column-gap: 24px;
}

.button_line {
  background-color: #fff;
}

.change-locale-btn {
  color: #057857 !important;
}

@media only screen and (min-width: 700px) and (max-width: 960px) {
  .link-list {
    gap: 0 15px;
  }

  .button-wrapper {
    gap: 0 12px;
  }
}

@media only screen and (max-width: 699px) {
  .navigation {
    display: none;
  }
}
</style>
