<template>
  <main style="overflow-x: hidden">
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

<style>
.testimonial-wrapper {
  margin-top: 10px;
}

.testimonial-wrapper img {
  height: 25px;
  margin-right: 20px;
  margin-bottom: 10px;
}

@media only screen and (min-width: 700px) {
  .text-container {
    padding-left: 70px;
  }
}

@media only screen and (min-width: 700px) {
  .break-on-lg::before {
    content: "\A";
    white-space: pre;
  }
}
}
</style>
