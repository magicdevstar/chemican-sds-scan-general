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
						:value="boilingPointInequaritySign"
						:rules="[required]"
						:items="section9InequarityList"
						@input="updateBoilingPointInequaritySign"
						name="section9InequarityList"
						label="沸点不等号"
						outlined
					/>
				</v-col>      
			</v-row>
			<v-row>
				<v-col
					v-if="boilingPointInequaritySign <= 3 || boilingPointInequaritySign >= 6"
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
						:suffix="boilingPointUnit + inequalityMin(boilingPointInequaritySign)"
					></v-text-field>
				</v-col>
				<v-col
					v-if="boilingPointInequaritySign >= 4"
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
						:suffix="boilingPointUnit + inequalityMax(boilingPointInequaritySign)"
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
section9InequarityList,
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
  boilingPointInequaritySignMin: {
    type: String,
    required: true,
  },
  boilingPointInequaritySignMax: {
    type: String,
    required: true,
  },
  measurementMethod: {
    type: String,
    required: true,
  },
  boilingPointInequaritySign: {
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
  (e: 'update:boilingPointInequaritySign', data: number):void;
}>();

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateBoilingPointUnit = (e: string): void => {
	emits('update:boilingPointUnit', e.value ?? e);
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

const updateBoilingPointInequaritySign = (e: number): void => {
	emits('update:boilingPointInequaritySign', e);
}

const updateMeasurementMethod = (e: string): void => {
	emits('update:measurementMethod', e);
}

const inequalityMin = (inequarityMin: number): string => {
  switch (inequarityMin) {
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

const inequalityMax = (inequarityMax: number): string => {
  switch (inequarityMax) {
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

	if (props.boilingPointMin == props.boilingPointMax) {
		updateBoilingPointInequaritySign(1);
	} else if (props.boilingPointMax == TEMPERATURE_MAXIMUM) {
		switch (props.boilingPointInequaritySignMin) {
			case '≧':
				updateBoilingPointInequaritySign(2);
				break;
			case '>':
				updateBoilingPointInequaritySign(3);
				break;
			default:
				updateBoilingPointInequaritySign(9);
				break;
		}
	} else if (props.boilingPointMin == TEMPERATURE_MINIMUM) {
		switch (props.boilingPointInequaritySignMax) {
			case '≦':
				updateBoilingPointInequaritySign(4);
				break;
			case '<':
				updateBoilingPointInequaritySign(5);
				break;
			default:
				updateBoilingPointInequaritySign(9);
				break;
		}
	} else {
		if (props.boilingPointInequaritySignMin == '≧' && props.boilingPointInequaritySignMax == '≦') {
			updateBoilingPointInequaritySign(6);
		} else if (props.boilingPointInequaritySignMin == '≧' && props.boilingPointInequaritySignMax == '<') {
			updateBoilingPointInequaritySign(7);
		} else if (props.boilingPointInequaritySignMin == '>' && props.boilingPointInequaritySignMax == '≦') {
			updateBoilingPointInequaritySign(8);
		} else if (props.boilingPointInequaritySignMin == '>' && props.boilingPointInequaritySignMax == '<') {
			updateBoilingPointInequaritySign(9);
		} else {
			updateBoilingPointInequaritySign(9);
		}
	}
});
</script>
<style scoped>
.text-field-input-right >>> input {
  text-align: right;
}
</style>
