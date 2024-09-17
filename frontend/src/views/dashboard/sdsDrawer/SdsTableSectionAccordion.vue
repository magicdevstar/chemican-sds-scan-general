<template>
  <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
    <v-card-text @click="toggleSection">
      <div
        v-if="!isShow"
        class="content-subtitle section-card-title"
        style="
          position: relative;
          top: 0;
          left: 0;
          width: 100%;
          height: 100%;
          background-color: white;
          opacity: 0.3;
          z-index: 10;
        "
      >
        <div class="title-text">
          <slot name="title"></slot>
        </div>
        <div class="icon-wrapper">
          <v-icon :class="{ 'opened-icon': !isClosed }"
            >mdi-triangle-outline</v-icon
          >
        </div>
      </div>
      <div v-else class="content-subtitle section-card-title">
        <div class="title-text">
          <slot name="title"></slot>
        </div>
        <div class="icon-wrapper">
          <v-icon :class="{ 'opened-icon': !isClosed }"
            >mdi-triangle-outline</v-icon
          >
        </div>
      </div>
    </v-card-text>
    <div
      v-if="!isShow"
      :class="{ 'section-closed': isClosed }"
      style="
        position: relative;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-color: white;
        opacity: 0.3;
        z-index: 10;
      "
    >
      <slot name="content"></slot>
    </div>
    <div v-else :class="{ 'section-closed': isClosed }">
      <slot name="content"></slot>
    </div>
  </v-card>
</template>

<script setup lang="ts">
import { ref } from 'vue';

defineProps({
  isShow: {
    type: Boolean,
    defalt: false,
    required: true,
  },
});

const isClosed = ref(false);

const toggleSection = () => {
  isClosed.value = !isClosed.value;
};
</script>

<style scoped>
.section-card-title {
  display: flex;
  cursor: pointer;
}

.title-text {
  flex: 1 1 auto;
}
.section-closed {
  display: none;
}

.icon-wrapper {
  align-items: flex-start;
}

.opened-icon {
  transform: rotate(180deg);
}
</style>
