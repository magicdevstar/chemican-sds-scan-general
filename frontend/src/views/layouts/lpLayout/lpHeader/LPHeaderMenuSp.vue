<template>
  <div class="navigation">
    <v-navigation-drawer
      v-model="drawer"
      :style="{ top: '90px' }"
      overlay-opacity="0.5"
      fixed
      temporary
      right
      hide-overlay
      width="100%"
      height="auto"
      class="drawer-style"
    >
      <v-list nav class="list">
        <v-list-item-group
          active-class="list-group primary--text font-weight-bold"
        >
          <v-list-item class="list-item">
            <router-link
              class="link"
              :to="{ name: 'top', hash: '#s03' }"
              @click.native="scrollToSection('#s03')"
            >
              <v-list-item-title class="font-weight-bold">
                {{ $t(sharedMessages.features) }}
              </v-list-item-title>
            </router-link>
          </v-list-item>
          <v-list-item class="list-item">
            <router-link
              class="link"
              :to="{ name: 'top', hash: '#s05' }"
              @click.native="scrollToSection('#s05')"
            >
              <v-list-item-title class="font-weight-bold">
                {{ $t(sharedMessages.pricing) }}
              </v-list-item-title>
            </router-link>
          </v-list-item>
          <v-list-item class="list-item">
            <router-link class="link" :to="{ name: 'corporate' }">
              <v-list-item-title class="font-weight-bold">
                {{ $t(sharedMessages.company) }}
              </v-list-item-title>
            </router-link>
          </v-list-item>
          <v-list-item v-if="$i18n.locale === 'ja'" class="list-item">
            <router-link class="button button_line" to="/login">
              <v-list-item-title class="font-weight-bold">
                {{ $t(sharedMessages.login) }}
              </v-list-item-title>
            </router-link>
          </v-list-item>
          <v-list-item class="list-item">
            <a :href="chemicanUrl + '/signup'" class="button">
              {{ $t(sharedMessages.register) }}
            </a>
          </v-list-item>
        </v-list-item-group>
      </v-list>
    </v-navigation-drawer>

    <v-icon
      v-if="!drawer"
      class="navigation-icon"
      size="26"
      color="primary"
      @click="drawer = true"
    >
      mdi-menu
    </v-icon>
    <v-icon v-if="drawer" size="26" color="primary" @click="drawer = false">
      mdi-close
    </v-icon>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue';
import sharedMessages from '@/lib/shared-messages';

const props = defineProps({
  drawerOpened: Boolean,
});

const emit = defineEmits<{
  (e: 'toggleDrawer', opened: boolean): void;
}>();

const drawer = computed({
  get: () => {
    return props.drawerOpened;
  },
  set: (opened: boolean) => {
    emit('toggleDrawer', opened);
  },
});

const scrollToSection = (sectionId) => {
  const section = document.querySelector(sectionId);

  if (section) {
    section.scrollIntoView({ behavior: 'smooth' });
  }

  emit('toggleDrawer', false);
};

const chemicanUrl = process.env.VUE_APP_CHEMICAN_URL;
</script>

<style lang="scss" scoped>
.navigation {
  justify-self: right;
  align-self: center;
}

.list {
  padding: 0 32px;
}

.list-item {
  min-height: 21px;

  &:not(:last-child):not(:only-child) {
    margin-bottom: 32px;
  }
}

.drawer-style {
  box-shadow: none;
  -webkit-box-shadhow: none;
  padding-bottom: 32px;
}

.button_line {
  background-color: #fff;
}

.close-icon {
  height: 30px;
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
  .navigation-icon,
  .close-icon {
    display: none !important;
  }
}
</style>
