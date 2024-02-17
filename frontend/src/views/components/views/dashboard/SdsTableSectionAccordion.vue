<template>
  <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
    <v-card-text @click="toggleSection">
      <div class="content-subtitle section-card-title">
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
    <div :class="{ 'section-closed': isClosed }">
      <slot name="content"></slot>
    </div>
  </v-card>
</template>

<script setup lang="ts">
import { ref } from 'vue';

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
