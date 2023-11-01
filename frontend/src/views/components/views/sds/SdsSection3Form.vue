<template>
  <v-form ref="form" :value="isValid" @input="updateIsValid">
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col>
          <v-select
            :value="composition"
            :rules="[requiredSelection]"
            :items="compositionList"
            @input="updateComposition"
            name="composition"
            label="単一 or 混合物（Substance or mixture）"
            class="sds-input"
            data-cy="sds_table_admin_section3__new--composition"
          />
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import {
compositionList,
} from '@/lib/formItem';

import {
requiredSelection,
} from '@/lib/rule';

defineProps({
  isEditing: {
    type: Boolean,
    required: true,
  },
  isValid: {
    type: Boolean,
    required: true,
  },
  composition: {
    type: String,
    required: true,
  },
});

const form = ref<any | null>(null);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:composition', data: string): void;
}>();

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateComposition = (e: string): void => {
  emits('update:composition', e);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
