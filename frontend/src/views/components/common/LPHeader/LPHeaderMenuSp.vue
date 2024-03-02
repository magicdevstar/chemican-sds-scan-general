<template>
  <div class="navigation">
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
              class="link"
              :to="{ name: 'top', hash: '#s03' }"
              @click.native="scrollToSection('#s03')"
              ><v-list-item-title class="font-weight-bold">{{
                $t('header.features')
              }}</v-list-item-title>
            </router-link>
          </v-list-item>
          <v-list-item>
            <router-link
              class="link"
              :to="{ name: 'top', hash: '#s05' }"
              @click.native="scrollToSection('#s05')"
              ><v-list-item-title class="font-weight-bold">{{
                $t('header.pricing')
              }}</v-list-item-title></router-link
            >
          </v-list-item>
          <v-list-item>
            <router-link class="link" :to="{ name: 'corporate' }"
              ><v-list-item-title class="font-weight-bold">{{
                $t('header.company')
              }}</v-list-item-title></router-link
            >
          </v-list-item>
          <v-list-item v-if="$i18n.locale === 'ja'">
            <router-link class="link" to="/login"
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

    <v-app-bar-nav-icon
        @click="drawer = true"
        class="navigation-icon"
        color="primary"
      ></v-app-bar-nav-icon>
    </div>    
</template>

<script setup lang="ts">
import { ref } from 'vue';
const drawer = ref(false);

const scrollToSection = (sectionId) => {
  const section = document.querySelector(sectionId);

  if (section) {
    section.scrollIntoView({ behavior: 'smooth' });
  }

  drawer.value = false; // ドロワーを閉じる
};
</script>

<style lang="scss" scoped>
.navigation {
  justify-self: right;
  align-self: center;
}

.close-icon {
  position: absolute;
  top: 18px;
  right: 18px;
  cursor: pointer;
  z-index: 1000;
}

.link {
  text-decoration: none;
}

@media only screen and (min-width: 700px) {
  .navigation-icon {
    display: none;
  }
}
</style>