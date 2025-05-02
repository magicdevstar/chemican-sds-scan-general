<template>
  <svg
    :width="size"
    :height="size"
    viewBox="0 0 24 24"
    fill="none"
    xmlns="http://www.w3.org/2000/svg"
  >
    <g id="menu">
      <path
        id="Vector"
        d="M11.9616 5.24929C12.0339 5.42401 12.0041 5.57315 11.8722 5.69673L8.7255 8.84801V13.5909C8.7255 13.7699 8.64252 13.8956 8.47657 13.968C8.42125 13.9893 8.36806 14 8.317 14C8.20211 14 8.10637 13.9595 8.02977 13.8786L6.39578 12.2422C6.31493 12.1612 6.2745 12.0653 6.2745 11.9545V8.84801L3.12779 5.69673C2.99588 5.57315 2.96609 5.42401 3.03843 5.24929C3.11077 5.0831 3.2363 5 3.41501 5H11.585C11.7637 5 11.8892 5.0831 11.9616 5.24929Z"
        fill="currentColor"
      />
      <path
        id="Vector_2"
        d="M15 7H21V9H15V7ZM11.5833 12H21V14H11.5833V12ZM6 17H21V19H6V17Z"
        fill="currentColor"
      />
    </g>
  </svg>
</template>
<script setup lang="ts">
type Props = {
  size?: number;
};
withDefaults(defineProps<Props>(), {
  size: 24,
});
</script>
