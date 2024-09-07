<template>
  <div class="mx-2">
    <SdsSection2LabelForm
      :is-editing="isEditing"
      :bomb="sdsSection2Label.bomb"
      :fire="sdsSection2Label.fire"
      :fire-circle="sdsSection2Label.fire_circle"
      :gas="sdsSection2Label.gas"
      :toxic="sdsSection2Label.toxic"
      :corrosion="sdsSection2Label.corrosion"
      :exclamation="sdsSection2Label.exclamation"
      :health="sdsSection2Label.health"
      :environment="sdsSection2Label.environment"
      @update:bomb="updateBomb"
      @update:fire="updateFire"
      @update:fireCircle="updateFireCircle"
      @update:gas="updateGas"
      @update:toxic="updateToxic"
      @update:corrosion="updateCorrosion"
      @update:exclamation="updateExclamation"
      @update:health="updateHealth"
      @update:environment="updateEnvironment"
    />
    <SdsSection2LabelSignalWordsForm
      :is-valid="isValid"
      :is-editing="isEditing"
      :signal-words="sdsSection2Label.signal_words"
      @update:signalWords="updateSignalWords"
      @update:isValid="updateIsValid"
    />
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref, PropType } from 'vue';

import { SdsSection2Label } from '@/interfaces/model/general/sds';
import SdsSection2LabelForm from '@/views/dashboard/SdsDrawer/forms/SdsSection2LabelForm.vue';
import SdsSection2LabelSignalWordsForm from '@/views/dashboard/SdsDrawer/forms/SdsSection2LabelSignalWordsForm.vue';
import { VForm } from 'vuetify/lib/components';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  isValid: {
    type: Boolean,
    default: false,
  },
  sdsSection2Label: {
    type: Object as PropType<SdsSection2Label>,
    required: true,
  },
});

const form = ref<InstanceType<typeof VForm> | null>(null);
const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:sdsSection2Label', data: SdsSection2Label): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateBomb = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.bomb = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateFire = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.fire = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateFireCircle = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.fire_circle = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateGas = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.gas = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateToxic = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.toxic = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateCorrosion = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.corrosion = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateExclamation = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.exclamation = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateHealth = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.health = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateEnvironment = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.environment = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateSignalWords = (e: string) => {
  const updatedData = { ...props.sdsSection2Label };

  updatedData.signal_words = e;
  emits('update:sdsSection2Label', updatedData);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
