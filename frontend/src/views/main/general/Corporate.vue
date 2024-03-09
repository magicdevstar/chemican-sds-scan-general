<template>
  <main class="main">
    <Section01 />
    <Section02 />
    <Section03 />
    <Section04 />
    <Section05 />
  </main>
</template>

<script setup lang="ts">
import Section01 from '@/views/components/views/corporate/Section01.vue'
import Section02 from '@/views/components/views/corporate/Section02.vue'
import Section03 from '@/views/components/views/corporate/Section03.vue'
import Section04 from '@/views/components/views/corporate/Section04.vue'
import Section05 from '@/views/components/views/corporate/Section05.vue'
</script>

<style lang="scss" scoped>
.main {
  overflow-x: hidden;
}
</style>
