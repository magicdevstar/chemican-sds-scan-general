<template>
  <div class="pseudo-wrapper">
    <div class="pseudo-content"></div>
  </div>
</template>

<script lang="ts" setup>
import { nextTick, onMounted, watch } from 'vue';

const props = defineProps<{
  isLoading: boolean;
}>();

const synchronizeScroll = () => {
  const tableWrapper = document.querySelector<HTMLElement>(
    '.v-data-table__wrapper'
  );
  const wrapper = document.querySelector<HTMLElement>('.pseudo-wrapper');
  const content = document.querySelector<HTMLElement>('.pseudo-content');

  if (!tableWrapper || !wrapper || !content) {
    // for log of eidth size
    console.log(
      '[synchronizeScroll] pseudo-content width =',
      content.style.width
    );
    return;
  }

  const tableElement = tableWrapper.querySelector('table');

  if (!tableElement) {
    return;
  }

  const dataTableContentWidth = tableElement.getBoundingClientRect().width;

  content.style.width = `${dataTableContentWidth}px`;
  tableWrapper.onscroll = () => {
    wrapper.scrollLeft = tableWrapper.scrollLeft;
  };
  wrapper.onscroll = function () {
    tableWrapper.scrollLeft = wrapper.scrollLeft;
  };

  const updateWidth = () => {
    const dataTableContentWidth = tableElement.scrollWidth;
    content.style.width = `${dataTableContentWidth}px`;
  };

  const resizeObserver = new ResizeObserver(() => {
    updateWidth();
  });
  resizeObserver.observe(tableElement);
  window.addEventListener('resize', updateWidth);
};

onMounted(() => {
  nextTick(() => {
    synchronizeScroll();
  });
});

watch(
  () => props.isLoading,
  () => {
    if (!props.isLoading) {
      synchronizeScroll();
    }
  }
);
</script>

<style scoped lang="scss">
.pseudo-wrapper {
  width: 100%;
  overflow-x: scroll;
  overflow-y: hidden;
  top: 64px;
  position: sticky;
  z-index: 4;
}

.pseudo-content {
  height: 10px;
  background-color: white;
}
</style>
