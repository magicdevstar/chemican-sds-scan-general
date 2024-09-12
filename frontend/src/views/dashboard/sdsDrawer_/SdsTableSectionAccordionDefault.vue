<template>
  <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
    <div>
      <slot name="content"></slot>
    </div>
  </v-card>
</template>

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
