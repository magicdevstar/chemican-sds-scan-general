<template>
  <v-form
    class="flex-table-container"
    :value="isValid"
    @input="updateIsValid"
    ref="formSection9"
  >
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col cols="12">
          <v-combobox
            :rules="[required]"
            :items="textFormList"
            :value="condition"
            :readonly="!isEditing"
            @change="updateCondition"
            name="condition"
            hide-selected
            label="外観 / Appearance"
            type="text"
            outlined
            hint="Enterで入力項目を確定"
            class="sds-input"
          />
          <v-combobox
            :rules="[required]"
            :items="textFormList"
            :value="physicalCondition"
            :readonly="!isEditing"
            @change="updatePhysicalCondition"
            outlined
            name="physicalState"
            label="物理的状態 / Physical State"
            hint="Enterで入力項目を確定"
            type="text"
          />
          <v-combobox
            :rules="[required]"
            :readonly="!isEditing"
            :items="textFormList"
            :value="form"
            @change="updateForm"
            outlined
            hint="Enterで入力項目を確定"
            label="形状・性状 / Form"
          />

          <template>
            <div class="mt-8">
              <div class="mb-3 font-weight-bold">引火点</div>
              <div
                class="mt-8"
                v-for="(flashPoint, index) in flashPointList"
                v-if="!flashPoint.deleted_at"
              >
                <small class="font-weight-bold"
                  >引火点 {{ index + 1 }}</small
                >

                <v-row>
                  <v-col>
                    <v-select
                      :rules="[requiredSelection]"
                      :readonly="!isEditing"
                      :items="section9FlashPointList"
                      :value="flashPoint.flash_point_unit"
                      @input="updateFlashPointUnit($event, index)"
                      outlined
                      label="単位"
                      class="select-operator text-center"
                    >
                      <template v-slot:prepend>
                        <v-btn
                          @click="deleteFlashPoint(index)"
                          x-small
                          fab
                          depressed
                          outlined
                          color="error"
                        >
                          <v-icon>mdi-delete</v-icon>
                        </v-btn>
                      </template>
                    </v-select>
                  </v-col>
                  <v-col>
                    <v-text-field
                      :readonly="!isEditing"
                      :value="flashPoint.measurement_method"
                      @input="updateFlashPointMeasurementMethod($event, index)"
                      outlined
                      label="計測方法・測定方法・方法"
                      class="input-border-bottom"
                    ></v-text-field>
                  </v-col>
                  <v-col>
                    <v-select
                      :readonly="!isEditing"
                      :value="flashPointInequaritySignList[index]"
                      :rules="[required]"
                      :items="section9InequarityList"
                      @input="updateFlashPointInequaritySign($event, index)"
                      name="section9InequarityList"
                      label="引火点不等号"
                      outlined
                    />
                  </v-col>
                  <v-col
                    v-if="flashPointInequaritySignList[index] <= 3 || flashPointInequaritySignList[index] >= 6"
                  >
                    <v-text-field
                      :readonly="!isEditing"
                      :value="flashPoint.flash_point_min"
                      :rules="[isFloat]"
                      @input="updateFlashPointMin($event, index)"
                      hide-details
                      outlined
                      type="text"
                      class="input-border-bottom"
                      width="100px"
                      :suffix="flashPoint.flash_point_unit + inequalityMin(flashPointInequaritySignList[index])"
                    ></v-text-field>
                  </v-col>
                  <v-col
                    v-if="flashPointInequaritySignList[index] >= 4"
                  >
                    <v-text-field
                      :readonly="!isEditing"
                      :value="flashPoint.flash_point_max"
                      :rules="[isFloat]"
                      @input="updateFlashPointMax($event, index)"
                      hide-details
                      single-line
                      outlined
                      type="text"
                      class="input-border-bottom"
                      width="100px"
                      :suffix="flashPoint.flash_point_unit + inequalityMax(flashPointInequaritySignList[index])"
                    ></v-text-field>
                  </v-col>
                </v-row>
              </div>
              <v-row>
                <v-col>
                  <v-btn
                    @click="addFlashPoint"
                    depressed
                    outlined
                    block
                    color="primary"
                  >
                    <v-icon>mdi-plus</v-icon>引火点を追加
                  </v-btn>
                </v-col>
              </v-row>
            </div>
          </template>
          <template>
            <div class="mt-8">
              <div class="mb-3 font-weight-bold">沸点</div>
              <div
                class="mt-8"
                v-for="(boilingPoint, index) in boilingPointList"
                v-if="!boilingPoint.deleted_at"
              >
                <small class="font-weight-bold">沸点 {{ index + 1 }}</small>
                <v-row>
                  <v-col>
                    <v-select
                      :rules="[requiredSelection]"
                      :readonly="!isEditing"
                      :items="section9FlashPointList"
                      :value="boilingPoint.boiling_point_unit"
                      @input="updateBoilingPointUnit($event, index)"
                      outlined
                      label="単位"
                      class="select-operator text-center"
                    >
                      <template v-slot:prepend>
                        <v-btn
                          @click="deleteBoilingPoint(index)"
                          x-small
                          fab
                          outlined
                          depressed
                          color="error"
                        >
                          <v-icon>mdi-delete</v-icon>
                        </v-btn>
                      </template>
                    </v-select>
                  </v-col>
                  <v-col>
                    <v-text-field
                      :readonly="!isEditing"
                      :value="boilingPoint.measurement_method"
                      @input="updateBoilingPointMeasurementMethod($event, index)"
                      hide-details
                      outlined
                      label="計測方法・測定方法・方法"
                      class="input-border-bottom"
                    ></v-text-field>
                  </v-col>
                  <v-col>
                    <v-select
                      :readonly="!isEditing"
                      :rules="[required]"
                      :items="section9InequarityList"
                      :value="boilingPointInequaritySignList[index]"
                      @input="updateBoilingPointInequaritySign($event, index)"
                      name="section9InequarityList"
                      label="沸点不等号"
                      outlined
                      class="sds-input"
                    />
                  </v-col>
                  <v-col
                    v-if="boilingPointInequaritySignList[index] <= 3 || boilingPointInequaritySignList[index] >= 6"
                  >
                    <v-text-field
                      :readonly="!isEditing"
                      :value="boilingPoint.boiling_point_min"
                      :rules="[isFloat]"
                      @input="updateBoilingPointMin($event, index)"
                      hide-details
                      outlined
                      type="text"
                      class="input-border-bottom"
                      width="100px"
                      :suffix="boilingPoint.boiling_point_unit + inequalityMin(boilingPointInequaritySignList[index])"
                    ></v-text-field>
                  </v-col>
                  <v-col
                    v-if="boilingPointInequaritySignList[index] >= 4"
                  >
                    <v-text-field
                      :readonly="!isEditing"
                      :value="boilingPoint.boiling_point_max"
                      :rules="[isFloat]"
                      @input="updateBoilingPointMax($event, index)"
                      hide-details
                      outlined
                      type="number"
                      class="input-border-bottom"
                      width="100px"
                      :suffix="boilingPoint.boiling_point_unit + inequalityMax(boilingPointInequaritySignList[index])"
                    ></v-text-field>
                  </v-col>
                </v-row>
              </div>
              <v-row>
                <v-col>
                  <v-btn
                    @click="addBoilingPoint"
                    depressed
                    outlined
                    block
                    color="primary"
                  >
                    <v-icon>mdi-plus</v-icon>沸点を追加
                  </v-btn>
                </v-col>
              </v-row>
            </div>
          </template>
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import {
  onMounted,
  PropType,
  ref,
} from 'vue'

import {
  SdsProduct,
  SdsSection9FlashPoint,
  SdsSection9BoilingPoint,
} from '@/interfaces/model/general/sds';
import { TEMPERATURE_MINIMUM, TEMPERATURE_MAXIMUM } from '@/lib/constant';
import {
  textFormList,
  section9InequarityList,
  section9FlashPointList,
} from '@/lib/formItem';
import {
  requiredSelection,
  required,
  isFloat,
} from '@/lib/rule';
import { FormItem } from '@/interfaces/lib/model';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  isValid: {
    type: Boolean,
    default: false,
  },
  sdsId: {
    type: String,
    required: true,
  },
  sdsSection9Id: {
    type: Number,
    required: true,
  },
  condition: {
    type: String,
    required: true,
  },
  physicalCondition: {
    type: String,
    required: true,
  },
  form: {
    type: String,
    required: true,
  },
  boilingPointList: {
    type: Array as PropType<Array<SdsSection9BoilingPoint>>,
    required: true,
  },
  flashPointList: {
    type: Array as PropType<Array<SdsSection9FlashPoint>>,
    required: true,
  },

  productIndex: {
    type: Number,
    default: 0,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    default: () => [],
  },
  flashPointInequaritySignList: {
    type: Array as PropType<Array<number>>,
    default: () => [],
    required: true,
  },
  boilingPointInequaritySignList: {
    type: Array as PropType<Array<number>>,
    default: () => [],
    required: true,
  },
});

const formSection9 = ref<string>('');

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:condition', data: string):void;
  (e: 'update:physicalCondition', data: string):void;
  (e: 'update:form', data: string):void;
  (e: 'update:flashPointList', data: Array<SdsSection9FlashPoint>):void;
  (e: 'update:boilingPointList', data: Array<SdsSection9BoilingPoint>):void;
  (e: 'update:flashPointInequaritySignList', data: Array<number>):void;
  (e: 'update:boilingPointInequaritySignList', data: Array<number>):void;
}>();

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateCondition = (e: string | FormItem): void => {
  emits('update:condition', e.value ?? e);
};

const updatePhysicalCondition = (e: string | FormItem): void => {
  emits('update:physicalCondition', e.value ?? e);
};

const updateForm = (e: string | FormItem): void => {
  emits('update:form', e.value ?? e);
};

const updateFlashPointUnit = (e: string | FormItem, index: number): void => {
  const flashPointList = structuredClone(props.flashPointList);
  flashPointList[index].flash_point_unit = e.value ?? e;

  emits('update:flashPointList', flashPointList);
};

const updateFlashPointMin = (e: string, index: number): void => {
  if (isNaN(Number(e))) {
    return;
  }
  const flashPointList = structuredClone(props.flashPointList);
  flashPointList[index].flash_point_min = Number(e);

  emits('update:flashPointList', flashPointList);
};

const updateFlashPointMax = (e: string, index: number): void => {
  if (isNaN(Number(e))) {
    return;
  }
  const flashPointList = structuredClone(props.flashPointList);
  flashPointList[index].flash_point_max = Number(e);

  emits('update:flashPointList', flashPointList);
};

const updateFlashPointMeasurementMethod = (e: string, index: number): void => {
  const flashPointList = structuredClone(props.flashPointList);
  flashPointList[index].measurement_method = e;

  emits('update:flashPointList', flashPointList);
};

const updateBoilingPointUnit = (e: string | FormItem, index: number): void => {
  const boilingPointList = structuredClone(props.boilingPointList);
  boilingPointList[index].boiling_point_unit = e.value ?? e;

  emits('update:boilingPointList', boilingPointList);
};

const updateBoilingPointMin = (e: string, index: number): void => {
  if (isNaN(Number(e))) {
    return;
  }
  const boilingPointList = structuredClone(props.boilingPointList);
  boilingPointList[index].boiling_point_min = Number(e);

  emits('update:boilingPointList', boilingPointList);
};

const updateBoilingPointMax = (e: string, index: number): void => {
  if (isNaN(Number(e))) {
    return;
  }
  const boilingPointList = structuredClone(props.boilingPointList);
  boilingPointList[index].boiling_point_max = Number(e);

  emits('update:boilingPointList', boilingPointList);
};

const updateBoilingPointMeasurementMethod = (e: string, index: number): void => {
  const boilingPointList = structuredClone(props.boilingPointList);
  boilingPointList[index].measurement_method = e;

  emits('update:boilingPointList', boilingPointList);
};

const updateFlashPointInequaritySign = (e: number, index: number): void => {
  const flashPointInequaritySignList = structuredClone(props.flashPointInequaritySignList);
  flashPointInequaritySignList[index] = e;

  emits('update:flashPointInequaritySignList', flashPointInequaritySignList);
}

const updateBoilingPointInequaritySign = (e: number, index: number): void => {
  const boilingPointInequaritySignList = structuredClone(props.boilingPointInequaritySignList);
  boilingPointInequaritySignList[index] = e;

  emits('update:boilingPointInequaritySignList', boilingPointInequaritySignList);
}

const addFlashPoint = () => {
  const flashPointInequaritySignList = structuredClone(props.flashPointInequaritySignList);
  const flashPointList = structuredClone(props.flashPointList);

  flashPointList.push({
    id: 0,
    sds_id: props.sdsId,
    sds_section9_id: props.sdsSection9Id,
    flash_point: '',
    flash_point_inequarity_sign_min: '=',
    flash_point_inequarity_sign_max: '=',
    flash_point_min: 0,
    flash_point_max: 0,
    flash_point_unit: '℃',
    measurement_method: '',
    note: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  flashPointInequaritySignList.push(1);

  emits('update:flashPointInequaritySignList', flashPointInequaritySignList);
  emits('update:flashPointList', flashPointList);
};

const addBoilingPoint = () => {
  const boilingPointInequaritySignList = structuredClone(props.boilingPointInequaritySignList);
  const boilingPointList = structuredClone(props.boilingPointList);

  boilingPointList.push({
    id: 0,
    sds_id: props.sdsId,
    sds_section9_id: props.sdsSection9Id,
    boiling_point: '',
    boiling_point_inequarity_sign_min: '=',
    boiling_point_inequarity_sign_max: '=',
    boiling_point_min: 0,
    boiling_point_max: 0,
    boiling_point_unit: '℃',
    measurement_method: '',
    note: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });

  boilingPointInequaritySignList.push(1);

  emits('update:boilingPointInequaritySignList', boilingPointInequaritySignList);
  emits('update:boilingPointList', boilingPointList);
};

const deleteFlashPoint = (index: number) => {
  const flashPointList = structuredClone(props.flashPointList);
  flashPointList[index].deleted_at = DateTime.utc().toString();

  emits('update:flashPointList', flashPointList);
};

const deleteBoilingPoint = (index: number) => {
  const boilingPointList = structuredClone(props.boilingPointList);
  boilingPointList[index].deleted_at = DateTime.utc().toString();

  emits('update:boilingPointList', boilingPointList);
};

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
  if (formSection9.value) {
    formSection9.value.validate();
  }
  props.flashPointInequaritySignList.splice(0);
  props.boilingPointInequaritySignList.splice(0);

  props.flashPointList.forEach((flashPoint: SdsSection9FlashPoint, index: number) => {
    if (flashPoint.flash_point_min == flashPoint.flash_point_max) {
      props.flashPointInequaritySignList.push(1);
    } else if (flashPoint.flash_point_max == TEMPERATURE_MAXIMUM) {
      switch (flashPoint.flash_point_inequarity_sign_min) {
        case '≧':
          props.flashPointInequaritySignList.push(2);
          break;
        case '>':
          props.flashPointInequaritySignList.push(3);
          break;
        default:
          props.flashPointInequaritySignList.push(9);
          break;
      }
    } else if (flashPoint.flash_point_min == TEMPERATURE_MINIMUM) {
      switch (flashPoint.flash_point_inequarity_sign_max) {
        case '≦':
          props.flashPointInequaritySignList.push(4);
          break;
        case '<':
          props.flashPointInequaritySignList.push(5);
          break;
        default:
          props.flashPointInequaritySignList.push(9);
          break;
      }
    } else {
      if (flashPoint.flash_point_inequarity_sign_min == '≧' && flashPoint.flash_point_inequarity_sign_max == '≦') {
        props.flashPointInequaritySignList.push(6);
      } else if (flashPoint.flash_point_inequarity_sign_min == '≧' && flashPoint.flash_point_inequarity_sign_max == '<') {
        props.flashPointInequaritySignList.push(7);
      } else if (flashPoint.flash_point_inequarity_sign_min == '>' && flashPoint.flash_point_inequarity_sign_max == '≦') {
        props.flashPointInequaritySignList.push(8);
      } else if (flashPoint.flash_point_inequarity_sign_min == '>' && flashPoint.flash_point_inequarity_sign_max == '<') {
        props.flashPointInequaritySignList.push(9);
      } else {
        props.flashPointInequaritySignList.push(9);
      }
    }
  })
  props.boilingPointList.forEach((boilingPoint: SdsSection9BoilingPoint, index: number) => {
    if (boilingPoint.boiling_point_min == boilingPoint.boiling_point_max) {
      props.boilingPointInequaritySignList.push(1);
    } else if (boilingPoint.boiling_point_max == TEMPERATURE_MAXIMUM) {
      switch (boilingPoint.boiling_point_inequarity_sign_min) {
        case '≧':
          props.boilingPointInequaritySignList.push(2);
          break;
        case '>':
          props.boilingPointInequaritySignList.push(3);
          break;
        default:
          props.boilingPointInequaritySignList.push(9);
          break;
      }
    } else if (boilingPoint.boiling_point_min == TEMPERATURE_MINIMUM) {
      switch (boilingPoint.boiling_point_inequarity_sign_max) {
        case '≦':
          props.boilingPointInequaritySignList.push(4);
          break;
        case '<':
          props.boilingPointInequaritySignList.push(5);
          break;
        default:
          props.boilingPointInequaritySignList.push(9);
          break;
      }
    } else {
      if (boilingPoint.boiling_point_inequarity_sign_min == '≧' && boilingPoint.boiling_point_inequarity_sign_max == '≦') {
        props.boilingPointInequaritySignList.push(6);
      } else if (boilingPoint.boiling_point_inequarity_sign_min == '≧' && boilingPoint.boiling_point_inequarity_sign_max == '<') {
        props.boilingPointInequaritySignList.push(7);
      } else if (boilingPoint.boiling_point_inequarity_sign_min == '>' && boilingPoint.boiling_point_inequarity_sign_max == '≦') {
        props.boilingPointInequaritySignList.push(8);
      } else if (boilingPoint.boiling_point_inequarity_sign_min == '>' && boilingPoint.boiling_point_inequarity_sign_max == '<') {
        props.boilingPointInequaritySignList.push(9);
      } else {
        props.boilingPointInequaritySignList.push(9);
      }
    }
  });
});
</script>
<style scoped>
.text-field-input-right >>> input {
  text-align: right;
}
</style>
