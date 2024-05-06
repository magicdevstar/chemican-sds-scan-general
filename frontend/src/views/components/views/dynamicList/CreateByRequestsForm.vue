<template>
  <div>requests</div>
</template>

<script setup lang="ts">
import { Company } from '@/interfaces/vuex/company';

export type RequestsForm = {
  title: string;
  description: string;
};

const props = defineProps<{
  company: Company;
  form: {
    title: string;
    description: string;
  };
}>();
</script>

<style scoped lang="scss">

</style>
