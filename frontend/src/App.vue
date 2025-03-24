<template>
  <div id="app" :key="locale">
    <v-app>
      <v-main v-if="!initialized">
        <v-container fill-height>
          <v-layout align-center justify-center>
            <v-flex>
              <div :class="{ 'fade-in': showLoading, spinner: true }">
                <v-progress-circular
                  size="30"
                  width="3"
                  indeterminate
                  color="primary"
                ></v-progress-circular>
                <div class="mx-3">{{ $t(m.fetchingUserData) }}</div>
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
import { dispatchUserLogOut, dispatchInit } from '@/store/main/actionsMain';
import { readUserLocale, readInitialized } from '@/store/main/getters';
import BaseNotificationsManager from '@/views/base/BaseNotificationsManager.vue';

const m = defineMessages({
  fetchingUserData: 'ユーザーデータを取得しています...',
});

const initialized = computed(() => readInitialized(store));
const showLoading = ref(false);

onMounted(async function () {
  dispatchInit(store);
  // Delaying the rendering of the loading spinner to avoid flickering.
  setTimeout(() => {
    showLoading.value = true;
  }, 500);
});

const locale = computed(() => readUserLocale(store));

const logout = async (): Promise<void> => {
  await dispatchUserLogOut(store);
};
</script>

<style scoped lang="scss">
.spinner {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  opacity: 0;
  transition: opacity 0.2s ease-in-out;
}

.fade-in {
  opacity: 1;
}
</style>
