<template>
  <v-form
    ref="formSection9"
    class="flex-table-container"
    :value="isValid"
    @input="updateIsValid"
  >
    <v-container>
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
            :value="flashPointInequalitySign"
            :rules="[required]"
            :items="getSection9InequalityList()"
            name="section9InequalityList"
            :label="$t(m.flashPointInequalitySign)"
            outlined
            @input="updateFlashPointInequalitySign"
          />
        </v-col>
      </v-row>
      <v-row>
        <v-col
          v-if="flashPointInequalitySign <= 3 || flashPointInequalitySign >= 6"
        >
          <v-text-field
            :readonly="!isEditing"
            :value="flashPointMin"
            :rules="[isFloat]"
            hide-details
            outlined
            type="text"
            width="100px"
            :suffix="
              TemperatureUnitId.fromId(unitId).text +
              inequalityMin(flashPointInequalitySign)
            "
            @input="updateFlashPointMin"
          ></v-text-field>
        </v-col>
        <v-col v-if="flashPointInequalitySign >= 4">
          <v-text-field
            :readonly="!isEditing"
            :value="flashPointMax"
            :rules="[isFloat]"
            hide-details
            single-line
            outlined
            type="text"
            width="100px"
            :suffix="
              TemperatureUnitId.fromId(unitId).text +
              inequalityMax(flashPointInequalitySign)
            "
            @input="updateFlashPointMax"
          ></v-text-field>
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import {
  getTemperatureUnitList,
  getSection9InequalityList,
} from '@/lib/formItem';
import { isFloat, required } from '@/lib/rule';
import { TemperatureUnitId } from '@/lib/enum';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  flashPointInequalitySign: '引火点不等号',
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
  flashPointMin: {
    type: Number,
    required: true,
  },
  flashPointMax: {
    type: Number,
    required: true,
  },
  measurementMethod: {
    type: String,
    required: true,
  },
  flashPointInequalitySign: {
    type: Number,
    required: true,
  },
});

const form = ref<string>('');

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:unitId', data: number): void;
  (e: 'update:flashPointMin', data: number): void;
  (e: 'update:flashPointMax', data: number): void;
  (e: 'update:measurementMethod', data: string): void;
  (e: 'update:flashPointInequalitySign', data: number): void;
}>();

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateUnitId = (e: number): void => {
  emits('update:unitId', e);
};

const updateFlashPointMin = (e: string): void => {
  if (isNaN(Number(e))) {
    return;
  }

  emits('update:flashPointMin', Number(e));
};

const updateFlashPointMax = (e: string): void => {
  if (isNaN(Number(e))) {
    return;
  }

  emits('update:flashPointMax', Number(e));
};

const updateFlashPointInequalitySign = (e: number): void => {
  emits('update:flashPointInequalitySign', e);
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
