<template>
  <v-form
    class="flex-table-container"
    :value="isValid"
    @input="updateIsValid"
    ref="formSection9"
  >
    <v-container>
      <v-row>
        <v-col>
          <v-select
            :rules="[requiredSelection]"
            :readonly="!isEditing"
            :items="section9FlashPointList"
            :value="flashPointUnit"
            @input="updateFlashPointUnit"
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
            :value="flashPointInequaritySign"
            :rules="[required]"
            :items="section9InequarityList"
            @input="updateFlashPointInequaritySign"
            name="section9InequarityList"
            label="引火点不等号"
            outlined
          />
        </v-col>      
      </v-row>
      <v-row>
        <v-col
          v-if="flashPointInequaritySign <= 3 || flashPointInequaritySign >= 6"
        >
          <v-text-field
            :readonly="!isEditing"
            :value="flashPointMin"
            :rules="[isFloat]"
            @input="updateFlashPointMin"
            hide-details
            outlined
            type="text"
            width="100px"
            :suffix="flashPointUnit + inequalityMin(flashPointInequaritySign)"
          ></v-text-field>
        </v-col>
        <v-col
          v-if="flashPointInequaritySign >= 4"
        >
          <v-text-field
            :readonly="!isEditing"
            :value="flashPointMax"
            :rules="[isFloat]"
            @input="updateFlashPointMax"
            hide-details
            single-line
            outlined
            type="text"
            width="100px"
            :suffix="flashPointUnit + inequalityMax(flashPointInequaritySign)"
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
	section9FlashPointList,
	section9InequarityList,
} from '@/lib/formItem';
import {
	isFloat,
	required,
	requiredSelection,
} from '@/lib/rule';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  isValid: {
    type: Boolean,
    default: false,
  },
  flashPointUnit: {
    type: String,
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
  flashPointInequaritySignMin: {
    type: String,
    required: true,
  },
  flashPointInequaritySignMax: {
    type: String,
    required: true,
  },
  measurementMethod: {
    type: String,
    required: true,
  },
  flashPointInequaritySign: {
    type: Number,
    required: true,
  },
});

const form = ref<string>('');

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:flashPointUnit', data: string):void;
  (e: 'update:flashPointMin', data: number):void;
  (e: 'update:flashPointMax', data: number):void;
  (e: 'update:measurementMethod', data: string):void;
  (e: 'update:flashPointInequaritySign', data: number):void;
}>();

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateFlashPointUnit = (e: string): void => {
	emits('update:flashPointUnit', e.value ?? e);
}
const updateFlashPointMin = (e: string): void => {
  if (isNaN(Number(e))) {
    return;
  }

	emits('update:flashPointMin', Number(e));
}

const updateFlashPointMax = (e: string): void => {
  if (isNaN(Number(e))) {
    return;
  }

	emits('update:flashPointMax', Number(e));
}

const updateFlashPointInequaritySign = (e: number): void => {
	emits('update:flashPointInequaritySign', e);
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

	if (props.flashPointMin == props.flashPointMax) {
		updateFlashPointInequaritySign(1);
	} else if (props.flashPointMax == TEMPERATURE_MAXIMUM) {
		switch (props.flashPointInequaritySignMin) {
			case '≧':
				updateFlashPointInequaritySign(2);
				break;
			case '>':
				updateFlashPointInequaritySign(3);
				break;
			default:
				updateFlashPointInequaritySign(9);
				break;
		}
	} else if (props.flashPointMin == TEMPERATURE_MINIMUM) {
		switch (props.flashPointInequaritySignMax) {
			case '≦':
				updateFlashPointInequaritySign(4);
				break;
			case '<':
				updateFlashPointInequaritySign(5);
				break;
			default:
				updateFlashPointInequaritySign(9);
				break;
		}
	} else {
		if (props.flashPointInequaritySignMin == '≧' && props.flashPointInequaritySignMax == '≦') {
			updateFlashPointInequaritySign(6);
		} else if (props.flashPointInequaritySignMin == '≧' && props.flashPointInequaritySignMax == '<') {
			updateFlashPointInequaritySign(7);
		} else if (props.flashPointInequaritySignMin == '>' && props.flashPointInequaritySignMax == '≦') {
			updateFlashPointInequaritySign(8);
		} else if (props.flashPointInequaritySignMin == '>' && props.flashPointInequaritySignMax == '<') {
			updateFlashPointInequaritySign(9);
		} else {
			updateFlashPointInequaritySign(9);
		}
	}
});
</script>
<style scoped>
.text-field-input-right >>> input {
  text-align: right;
}
</style>
