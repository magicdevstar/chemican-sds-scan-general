<template>
  <v-form ref="form" :value="isValid" @input="updateIsValid">
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col>
          <v-select
            :value="compositionId"
            :items="compositionList"
            name="compositionId"
            label="単一 or 混合物（Substance or mixture）"
            class="sds-input"
            data-cy="sds_table_admin_section3__new--composition"
            @input="updateCompositionId"
          />
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { compositionList } from '@/lib/formItem';
import { VForm } from 'vuetify/lib/components';

defineProps({
  isEditing: {
    type: Boolean,
    required: true,
  },
  isValid: {
    type: Boolean,
    required: true,
  },
  compositionId: {
    type: Number,
    required: true,
  },
});

const form = ref<InstanceType<typeof VForm> | null>(null);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:compositionId', data: number): void;
}>();

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateCompositionId = (e: number): void => {
  emits('update:compositionId', e);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
