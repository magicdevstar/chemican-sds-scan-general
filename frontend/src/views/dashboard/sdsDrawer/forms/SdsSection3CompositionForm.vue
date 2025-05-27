<template>
  <v-form ref="form" :value="isValid" @input="updateIsValid">
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col>
          <v-select
            :value="compositionId"
            :items="getCompositionList()"
            name="compositionId"
            :label="$t(m.substanceOrMixture)"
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
import { getCompositionList } from '@/lib/formItem';
import { VForm } from 'vuetify/lib/components';
import { defineMessages } from '@/lib/i18n';

const m = defineMessages({
  substanceOrMixture: '単一 or 混合物（Substance or mixture）',
});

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
