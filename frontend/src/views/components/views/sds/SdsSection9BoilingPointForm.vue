<template>
  <v-form
    :value="isValid"
    @input="updateIsValid"
    ref="formSection9"
  >
		<v-container class="px-5 mt-5">
			<v-row>
				<v-col>
					<v-select
						:rules="[requiredSelection]"
						:readonly="!isEditing"
						:items="section9BoilingPointList"
						:value="boilingPointUnit"
						@input="updateBoilingPointUnit"
						outlined
						label="単位"
					>
					</v-select>
				</v-col>
				<v-col>
					<v-text-field
						:readonly="!isEditing"
						:value="measurementMethod"
						@input="updateMeasurementMethod"
						outlined
						label="計測方法・測定方法・方法"
					></v-text-field>
				</v-col>
				<v-col>
					<v-select
						:readonly="!isEditing"
						:value="boilingPointInequalitySign"
						:rules="[required]"
						:items="section9InequalityList"
						@input="updateBoilingPointInequalitySign"
						name="section9InequalityList"
						label="沸点不等号"
						outlined
					/>
				</v-col>      
			</v-row>
			<v-row>
				<v-col
					v-if="boilingPointInequalitySign <= 3 || boilingPointInequalitySign >= 6"
				>
					<v-text-field
						:readonly="!isEditing"
						:value="boilingPointMin"
						:rules="[isFloat]"
						@input="updateBoilingPointMin"
						hide-details
						outlined
						type="text"
						width="100px"
						:suffix="boilingPointUnit + inequalityMin(boilingPointInequalitySign)"
					></v-text-field>
				</v-col>
				<v-col
					v-if="boilingPointInequalitySign >= 4"
				>
					<v-text-field
						:readonly="!isEditing"
						:value="boilingPointMax"
						:rules="[isFloat]"
						@input="updateBoilingPointMax"
						hide-details
						single-line
						outlined
						type="text"
						width="100px"
						:suffix="boilingPointUnit + inequalityMax(boilingPointInequalitySign)"
					></v-text-field>
				</v-col>
			</v-row>
		</v-container>
  </v-form>
</template>

<script setup lang="ts">
import {
onMounted,
ref,
} from 'vue';

import { TEMPERATURE_MAXIMUM, TEMPERATURE_MINIMUM } from '@/lib/constant';
import {
	section9BoilingPointList,
	section9InequalityList,
} from '@/lib/formItem';
import {
isFloat,
required,
requiredSelection,
} from '@/lib/rule'


const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  isValid: {
    type: Boolean,
    default: false,
  },
  boilingPointUnit: {
    type: String,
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
  (e: 'update:boilingPointUnit', data: string):void;
  (e: 'update:boilingPointMin', data: number):void;
  (e: 'update:boilingPointMax', data: number):void;
  (e: 'update:measurementMethod', data: string):void;
  (e: 'update:boilingPointInequalitySign', data: number):void;
}>();

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateBoilingPointUnit = (e: string): void => {
	emits('update:boilingPointUnit', e);
}

const updateBoilingPointMin = (e: string): void => {
  if (isNaN(Number(e))) {
    return;
  }

	emits('update:boilingPointMin', Number(e));
}

const updateBoilingPointMax = (e: string): void => {
  if (isNaN(Number(e))) {
    return;
  }

	emits('update:boilingPointMax', Number(e));
}

const updateBoilingPointInequalitySign = (e: number): void => {
	emits('update:boilingPointInequalitySign', e);
}

const updateMeasurementMethod = (e: string): void => {
	emits('update:measurementMethod', e);
}

const inequalityMin = (inequalityMin: number): string => {
  switch (inequalityMin) {
    case 1:
      return 'と等しい(=)';
    case 2:
      return '以上(≧)';
    case 3:
      return 'より大きい(>)';
    case 4:
      return '';
    case 5:
      return '';
    case 6:
      return '以上(≧)';
    case 7:
      return '以上(≧)';
    case 8:
      return 'より大きい(>)';
    case 9:
      return 'より大きい(>)';
    default:
      return '';
  }
};

const inequalityMax = (inequalityMax: number): string => {
  switch (inequalityMax) {
    case 1:
      return '';
    case 2:
      return '';
    case 3:
      return '';
    case 4:
      return '以下(≦)';
    case 5:
      return '未満(<)';
    case 6:
      return '以下(≦)';
    case 7:
      return '未満(<)';
    case 8:
      return '以下(≦)';
    case 9:
      return '未満(<)';
    default:
      return '';
  }
};

onMounted((): void => {
  if (form.value) {
		// @ts-ignore
    form.value.validate();
  }
});
</script>
<style scoped>
.text-field-input-right >>> input {
  text-align: right;
}
</style>
