<template>
  <header
    :class="{
      'general-header-scrolled': isScrolled,
      'general-header': !isScrolled,
    }"
  >
    <v-navigation-drawer
      v-model="drawer"
      fixed
      temporary
      right
      hide-overlay
      width="200"
      height="100vh"
      class="drawer-style"
    >
      <v-icon class="close-icon" @click="drawer = false" color="primary">
        mdi-close
      </v-icon>

      <v-list nav>
        <v-list-item-group active-class="primary--text font-weight-bold">
          <v-list-item>
            <router-link
              :to="{ name: 'top', hash: '#s03' }"
              @click.native="scrollToSection('#s03')"
              ><v-list-item-title class="font-weight-bold">{{
                $t('header.features')
              }}</v-list-item-title>
            </router-link>
          </v-list-item>
          <v-list-item>
            <router-link
              :to="{ name: 'top', hash: '#s05' }"
              @click.native="scrollToSection('#s05')"
              ><v-list-item-title class="font-weight-bold">{{
                $t('header.pricing')
              }}</v-list-item-title></router-link
            >
          </v-list-item>
          <v-list-item>
            <router-link :to="{ name: 'corporate' }"
              ><v-list-item-title class="font-weight-bold">{{
                $t('header.company')
              }}</v-list-item-title></router-link
            >
          </v-list-item>
          <v-list-item v-if="$i18n.locale === 'ja'">
            <router-link to="/login"
              ><v-list-item-title class="font-weight-bold">{{
                $t('header.login')
              }}</v-list-item-title></router-link
            >
          </v-list-item>
          <!-- 2024/02/17コメントアウト ICCのため -->
          <!-- <li>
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
          </li> -->
          <v-list-item>
            <template>
              <router-link to="signup" class="button">{{
                $t('header.register')
              }}</router-link>
            </template>
          </v-list-item>
        </v-list-item-group>
      </v-list>
    </v-navigation-drawer>

    <div class="general-header--wrap" :class="{ scrolled: isScrolled }">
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

      <v-app-bar-nav-icon
        @click="drawer = true"
        class="hidden-md-and-up"
        color="primary"
      ></v-app-bar-nav-icon>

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
          <router-link :to="{ name: 'corporate' }">{{
            $t('header.company')
          }}</router-link>
        </li>
        <li v-if="$i18n.locale === 'ja'">
          <router-link to="/login">{{ $t('header.login') }}</router-link>
        </li>
        <!-- 2024/02/17コメントアウト ICCのため -->
        <!-- <li>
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
        </li> -->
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
import { store } from '@/store/index';
import { dispatchSetUserLocale } from '@/store/main/actionsMain';
import { onMounted, onUnmounted, ref } from 'vue';

const isScrolled = ref(false);
const drawer = ref(false);

const changeLocale = (locale: string) => {
  dispatchSetUserLocale(store, locale);
};

const throttle = (func, limit) => {
  let lastFunc;
  let lastRan;
  return function () {
    const context = this;
    const args = arguments;
    if (!lastRan) {
      func.apply(context, args);
      lastRan = Date.now();
    } else {
      clearTimeout(lastFunc);
      lastFunc = setTimeout(function () {
        if (Date.now() - lastRan >= limit) {
          func.apply(context, args);
          lastRan = Date.now();
        }
      }, limit - (Date.now() - lastRan));
    }
  };
};

const handleScroll = throttle(() => {
  isScrolled.value = window.scrollY > 80;
}, 300);

const scrollToSection = (sectionId) => {
  const section = document.querySelector(sectionId);

  if (section) {
    section.scrollIntoView({ behavior: 'smooth' });
  }

  drawer.value = false; // ドロワーを閉じる
};

onMounted(async () => {
  window.addEventListener('scroll', handleScroll);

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

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll);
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

.general-header,
.general-header-scrolled {
  transition: padding 0.3s ease, background-color 0.3s ease,
    box-shadow 0.3s ease;
}

.general-header--wrap.scrolled {
  margin-top: 0px;
  padding: 10px 30px;
  background-color: #ffffff;
  position: sticky;
  top: 0;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.general-header {
  overflow: visible;
  z-index: 1000;
}
.general-header-scrolled {
  max-width: 100%;
  width: 100%;
  position: sticky;
  top: 0;
  left: 0;
  z-index: 1000;
  overflow: visible;
}

.hidden-md-and-up {
  @media (min-width: 700px) {
    display: none;
  }
}
.drawer-style {
  .v-navigation-drawer__border {
    display: none;
  }
  width: calc(100% - 200px);
}

.drawer-style a {
  text-decoration: none;
}

.close-icon {
  position: absolute;
  top: 18px;
  right: 18px;
  cursor: pointer;
  z-index: 1000;
}
</style>
