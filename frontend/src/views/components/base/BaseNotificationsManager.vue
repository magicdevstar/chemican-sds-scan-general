<template>
    <div>
      <v-snackbar v-model="show" :color="notificationColor" :key="snackbarKey">
        <v-progress-circular
          v-if="showProgress"
          class="ma-2"
          indeterminate
        ></v-progress-circular>
        {{ notificationContent }}
        <v-btn text @click="handleClose">閉じる</v-btn>
      </v-snackbar>
    </div>
  </template>
  
  <script setup lang="ts">
  import { ref, computed, watch } from 'vue';
  import { store } from '@/store/index';
  import { dispatchRemoveNotification } from '@/store/main/actionsMain';
  import { commitRemoveNotification } from '@/store/main/mutations';
  import { AppNotification } from '@/store/main/state';
  
  // State
  const show = ref(false);
  const showProgress = ref(false);
  const currentNotification = ref<AppNotification | null>(null);
  const snackbarKey = ref(0);
  
  // Methods
  const hideSnackbar = async (): Promise<void> => {
    show.value = false;
    await new Promise(resolve => setTimeout(resolve, 500));
  };
  
  const handleClose = async (): Promise<void> => {
    await hideSnackbar();
    await removeNotification();
  };
  
  const removeNotification = async (): Promise<void> => {
    if (currentNotification.value) {
      commitRemoveNotification(store, currentNotification.value);
    }
  };
  
  const updateNotification = (notification: AppNotification | null): void => {
    currentNotification.value = notification;
    showProgress.value = notification?.showProgress ?? false;
    show.value = Boolean(notification);
    snackbarKey.value += 1; // Increment key to force re-render
  };
  
  // Computed properties
  const notificationContent = computed(() => currentNotification.value?.content || '');
  const notificationColor = computed(() => currentNotification.value?.color || 'info');
  
  // Watcher
  watch(
    () => store.state.main.notifications[0],
    async (newNotification: AppNotification | null) => {
      if (newNotification !== currentNotification.value) {
        await hideSnackbar();
        updateNotification(newNotification);
        if (newNotification) {
          dispatchRemoveNotification(store, {
            notification: newNotification,
            timeout: 6500,
          });
        }
      }
    },
    { immediate: true }
  );
  </script>
  