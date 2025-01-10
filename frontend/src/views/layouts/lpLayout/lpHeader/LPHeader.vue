<template>
  <header
    :class="[
      'header',
      { 'is-scrolled': isScrolled, 'drawer-opened': drawerOpened },
    ]"
  >
    <router-link to="/">
      <template v-if="$i18n.locale === 'ja-JP'">
        <img
          src="/img/top/logo.min.svg"
          alt="ケミカン - SDSを正確にデータ化"
          class="logo"
        />
      </template>

      <template v-else>
        <img
          src="/img/top/logo.en.min.svg"
          alt="Chemical - Accurate SDS Data"
          class="logo"
        />
      </template>
    </router-link>
    <LPHeaderMenuSp
      :drawer-opened="drawerOpened"
      @toggleDrawer="handleToggleDrawer"
    />
    <LPHeaderMenuPc />
  </header>
</template>

<script setup lang="ts">
import LPHeaderMenuPc from '@/views/layouts/lpLayout/lpHeader/LPHeaderMenuPc.vue';
import LPHeaderMenuSp from '@/views/layouts/lpLayout/lpHeader/LPHeaderMenuSp.vue';

import { store } from '@/store/index';
import { dispatchSetUserLocale } from '@/store/main/actionsMain';
import { onMounted, onUnmounted, ref } from 'vue';

const isScrolled = ref(false);
const drawerOpened = ref(false);

const changeLocale = (locale: string) => {
  dispatchSetUserLocale(store, locale);
};

const handleScroll = () => {
  isScrolled.value = window.scrollY > 80;
};

const handleToggleDrawer = (opened: boolean) => {
  drawerOpened.value = opened;
};

onMounted(async () => {
  window.addEventListener('scroll', handleScroll);

  const params = new URLSearchParams(location.href.split('?')[1]);
  const lang = params.get('lang');

  if (lang === 'en' || lang === 'en-US') {
    changeLocale('en-US');
  }
});

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll);
});
</script>

<style lang="scss" scoped>
.header {
  width: 100%;
  padding: 32px 56px;
  display: grid;
  grid-auto-flow: column;
  grid-template-columns: 190px 1fr;
  position: fixed;
  top: 0;
  left: 0;
  z-index: 1000;
  transition:
    padding 0.2s ease,
    background-color 0.2s ease,
    box-shadow 0.2s ease;
}

.header.is-scrolled {
  margin-top: 0px;
  // padding: 10px 30px;
  background-color: #ffffff;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.header.drawer-opened {
  background-color: #ffffff;
}

.logo {
  width: 190px;
  height: 56px;
}

//for tablet
@media only screen and (min-width: 700px) and (max-width: 960px) {
  .header {
    padding: 35px 30px;
  }
}

//for sp
@media only screen and (max-width: 699px) {
  .header {
    padding: 25px 32px;
    grid-template-columns: 133px 1fr;
  }

  .logo {
    width: 133px;
    height: 40px;
  }
}
</style>
