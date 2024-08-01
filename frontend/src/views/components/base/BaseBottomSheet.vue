<template>
  <div tabindex="-1" class="v-dialog__content v-dialog__content--active">
    <transition name="bottom-sheet-transition">
      <div
        v-if="show"
        class="v-dialog v-bottom-sheet v-dialog--active v-dialog--persistent sds-selected-bottom-sheet"
      >
        <v-sheet class="sds-selected-bottom-sheet-child text-center">
          <div class="wrap-container d-flex align-center">
            <div class="bottom-sheet-buttons">
              <slot></slot>
            </div>
          </div>
        </v-sheet>
      </div>
    </transition>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  show: boolean;
}>();
</script>

<style scoped lang="scss">
.bottom-sheet-buttons {
  flex-grow: 1;
  display: flex;
  justify-content: space-between;
}
</style>
