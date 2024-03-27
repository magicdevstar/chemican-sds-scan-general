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
  // header size
  padding-top: 120px;
  overflow-x: hidden;
  background-repeat: no-repeat;
  background-position: top -77px right -20px;
  background-image: url("/img/corporate/hero-bg.png");
}

@media only screen and (max-width: 699px) {
  .main {
    // header size
    padding-top: 96px;
    background-size: 633px 586px;
    background-position: top 67px left 0px;
  }
}
</style>
