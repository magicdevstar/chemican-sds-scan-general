<template>
  <v-form ref="formSection9" :value="isValid" @input="updateIsValid">
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col>
          <v-select
            :rules="[required]"
            :readonly="!isEditing"
            :items="getTemperatureUnitList()"
            :value="unitId"
            outlined
            :label="$t(sharedMessages.unit)"
            @input="updateUnitId"
          >
          </v-select>
        </v-col>
        <v-col>
          <v-text-field
            :readonly="!isEditing"
            :value="measurementMethod"
            outlined
            :label="$t(sharedMessages.measurementMethod)"
            @input="updateMeasurementMethod"
          ></v-text-field>
        </v-col>
        <v-col>
          <v-select
            :readonly="!isEditing"
            :value="boilingPointInequalitySign"
            :rules="[required]"
            :items="getSection9InequalityList()"
            name="section9InequalityList"
            :label="$t(m.boilingPointInequalitySign)"
            outlined
            @input="updateBoilingPointInequalitySign"
          />
        </v-col>
      </v-row>
      <v-row>
        <v-col
          v-if="
            boilingPointInequalitySign <= 3 || boilingPointInequalitySign >= 6
          "
        >
          <v-text-field
            :readonly="!isEditing"
            :value="boilingPointMin"
            :rules="[isFloat]"
            hide-details
            outlined
            type="text"
            width="100px"
            :suffix="
              TemperatureUnitId.fromId(unitId).text +
              inequalityMin(boilingPointInequalitySign)
            "
            @input="updateBoilingPointMin"
          ></v-text-field>
        </v-col>
        <v-col v-if="boilingPointInequalitySign >= 4">
          <v-text-field
            :readonly="!isEditing"
            :value="boilingPointMax"
            :rules="[isFloat]"
            hide-details
            single-line
            outlined
            type="text"
            width="100px"
            :suffix="
              TemperatureUnitId.fromId(unitId).text +
              inequalityMax(boilingPointInequalitySign)
            "
            @input="updateBoilingPointMax"
          ></v-text-field>
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';

import {
  getTemperatureUnitList,
  getSection9InequalityList,
} from '@/lib/formItem';
import { isFloat, required } from '@/lib/rule';
import { TemperatureUnitId } from '@/lib/enum';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  boilingPointInequalitySign: '沸点不等号',
});

defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  isValid: {
    type: Boolean,
    default: false,
  },
  unitId: {
    type: Number,
    required: true,
  },
  boilingPointMin: {
    type: Number,
    required: true,
  },
  boilingPointMax: {
    type: Number,
    required: true,
  },
  measurementMethod: {
    type: String,
    required: true,
  },
  boilingPointInequalitySign: {
    type: Number,
    required: true,
  },
});

const form = ref<string>('');

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:unitId', data: number): void;
  (e: 'update:boilingPointMin', data: number): void;
  (e: 'update:boilingPointMax', data: number): void;
  (e: 'update:measurementMethod', data: string): void;
  (e: 'update:boilingPointInequalitySign', data: number): void;
}>();

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateUnitId = (e: number): void => {
  emits('update:unitId', e);
};

const updateBoilingPointMin = (e: string): void => {
  if (isNaN(Number(e))) {
    return;
  }

  emits('update:boilingPointMin', Number(e));
};

const updateBoilingPointMax = (e: string): void => {
  if (isNaN(Number(e))) {
    return;
  }

  emits('update:boilingPointMax', Number(e));
};

const updateBoilingPointInequalitySign = (e: number): void => {
  emits('update:boilingPointInequalitySign', e);
};

const updateMeasurementMethod = (e: string): void => {
  emits('update:measurementMethod', e);
};

const inequalityMin = (inequalityMin: number): string => {
  switch (inequalityMin) {
    case 1:
      return $t(sharedMessages.equal);
    case 2:
    case 6:
    case 7:
      return $t(sharedMessages.greaterThanOrEqual);
    case 3:
    case 8:
    case 9:
      return $t(sharedMessages.greaterThan);
    default:
      return '';
  }
};

const inequalityMax = (inequalityMax: number): string => {
  switch (inequalityMax) {
    case 4:
    case 6:
    case 8:
      return $t(sharedMessages.lessThanOrEqual);
    case 5:
    case 7:
    case 9:
      return $t(sharedMessages.lessThan);
    default:
      return '';
  }
};

onMounted((): void => {
  if (form.value) {
    // @ts-expect-error: validate method is missing type definition
    form.value.validate();
  }
});
</script>
<style scoped>
.text-field-input-right >>> input {
  text-align: right;
}
</style>
