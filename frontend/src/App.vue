<template>
  <div v-if="clerkLoaded" id="app" :key="locale">
    <v-app>
      <v-main v-if="!clerkLoaded">
        <v-container fill-height>
          <v-layout align-center justify-center>
            <v-flex>
              <div class="text-xs-center">
                <div class="headline my-5">{{ $t(m.loading) }}</div>
                <v-progress-circular
                  size="100"
                  indeterminate
                  color="primary"
                ></v-progress-circular>
              </div>
            </v-flex>
          </v-layout>
        </v-container>
      </v-main>
      <router-view v-else @logout="logout" />
      <BaseNotificationsManager />
    </v-app>
  </div>
</template>

<script setup lang="ts">
import { onMounted, computed, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { store } from '@/store/index';
import { dispatchUserLogOut } from '@/store/main/actionsMain';
import { readIsLoggedIn, readUserLocale } from '@/store/main/getters';
import BaseNotificationsManager from '@/views/base/BaseNotificationsManager.vue';

const m = defineMessages({
  loading: '読み込み中...',
});

let clerkLoaded = ref(false);

onMounted(async function () {
  await this.$isClerkReady();
  clerkLoaded.value = true;
});

const locale = computed(() => readUserLocale(store));

const logout = async (): Promise<void> => {
  await dispatchUserLogOut(store);
};
</script>
