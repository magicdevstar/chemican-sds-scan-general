<template>
  <div class="mb-2">
    <p v-if="label" class="item-label">{{ label }}</p>
    <div class="radio-group">
      <label v-for="(option, i) in options" :key="i" class="radio-button"
        ><input
          type="radio"
          :value="option.value"
          :name="name"
          :checked="option.value === value"
          @change="onChange"
        />
        <span class="radio-label">
          {{ option.label }}
        </span></label
      >
    </div>
  </div>
</template>

<script setup lang="ts">
import { PropType } from 'vue';

type Option = {
  label: string;
  value: string;
};

defineProps({
  label: {
    type: String,
    required: false,
    default: '',
  },
  name: {
    type: String,
    required: true,
  },
  value: {
    type: String,
    required: false,
    default: '',
  },
  options: {
    type: Array as PropType<Option[]>,
    required: true,
    default: () => [],
  },
});

const emits = defineEmits<{
  (e: 'change', value: string): void;
}>();

const onChange = (payload: Event) => {
  const target = payload.target as HTMLInputElement;
  emits('change', target.value);
};
</script>

<style scoped lang="scss">
.checkbox {
  flex: 0 0 25%;
}

.item-label {
  font-size: 14px;
  font-weight: 400;
  line-height: normal;
  margin-bottom: 6px;
}
.radio-group {
  display: flex;
  list-style-type: none;
  padding: 0;
  width: 100%;
  height: 48px;

  border-radius: 4px;
  border: 1px solid #e0e0e0;
}
.radio-button {
  display: flex;
  justify-content: center;
  align-items: center;
  flex: 1;
  border-right: 1px solid #e0e0e0;
  min-width: 0;
  &:first-child {
    border-radius: 3px 0 0 3px;
  }
  &:last-child {
    border-radius: 0 3px 3px 0;
    border-right: none;
  }
  &:has(input:checked) {
    background: #0f8277;
    color: #fff;
  }

  > input {
    display: none;
    &:checked {
      border-right: 1px solid #e0e0e0;
      & + span {
        font-weight: bold;
      }
    }
  }
  .radio-label {
    font-size: 15px;
  }
}
</style>
