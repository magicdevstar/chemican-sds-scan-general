<template>
  <div>
    <v-snackbar v-model="show" :color="currentNotificationColor">
      <v-progress-circular
        v-show="showProgress"
        class="ma-2"
        indeterminate
      ></v-progress-circular
      >{{ currentNotificationContent }}
      <v-btn text @click="close">閉じる</v-btn>
    </v-snackbar>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue';
import { store } from '@/store/index';
import { dispatchRemoveNotification } from '@/store/main/actionsMain';
import { commitRemoveNotification } from '@/store/main/mutations';
import { AppNotification } from '@/store/main/state';

const show = ref<boolean>(false);
const showProgress = ref<boolean>(false);
const currentNotification = ref<AppNotification | null>(null);

const hide = async (): Promise<void> => {
  show.value = false;
  // @ts-expect-error: Unreachable code error
  await new Promise((resolve) => setTimeout(() => resolve(), 500));
};

const close = async (): Promise<void> => {
  await hide();
  await removeCurrentNotification();
};

const removeCurrentNotification = async (): Promise<void> => {
  if (currentNotification.value) {
    commitRemoveNotification(store, currentNotification.value);
  }
};

const currentNotificationContent = computed((): string => {
  return (currentNotification.value && currentNotification.value.content) || '';
});

const currentNotificationColor = computed((): string => {
  return (
    (currentNotification.value && currentNotification.value.color) || 'info'
  );
});

const setNotification = async (
  notification: AppNotification | null
): Promise<void> => {
  if (show.value) {
    await hide();
  }
  if (notification) {
    currentNotification.value = notification;
    showProgress.value = notification.showProgress || false;
    show.value = true;
  } else {
    currentNotification.value = null;
  }
};

watch(
  () => store.state.main.notifications[0],
  async (newNotification: AppNotification | null) => {
    if (newNotification !== currentNotification.value) {
      await setNotification(newNotification);
      if (newNotification) {
        dispatchRemoveNotification(store, {
          notification: newNotification,
          timeout: 6500,
        });
      }
    }
  },
  { deep: true }
);
</script>
