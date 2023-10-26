<template>
  <v-form
    :value="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col>
          <v-text-field
            :readonly="!isEditing"
            :rules="[required]"
            :value="materialName"
            @input="updateMaterialName"
            label="化学物質名 / Chemical Name"
            outlined
            hide-details
          ></v-text-field>
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-combobox
            :readonly="!isEditing"
            :value="bindCas(casList)"
            :rules="[isNumberAndAlphabetsAndHyphenArray]"
            :items="textFormList"
            :disabled="!materialName"
            @change="updateCas"
            item-text="text"
            item-value="value"
            hide-details
            label="CAS番号 / CAS Number・CAS RN"
            outlined
            multiple
            chips
            small-chips
            deletable-chips
          />
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-combobox
            :readonly="!isEditing"
            :rules="[requiredSelection]"
            :items="textFormList"
            :value="encsNumberValue(encsNumber)"
            @change="updateEncsNumber"
            item-text="text"
            item-value="value"
            outlined
            multiple
            chips
            small-chips
            deletable-chips
            label="官報公示番号・官報公示番号（化審法）・化審法番号 / ENCS Number・CSCL Number"
            hide-details
          />
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-combobox
            :readonly="!isEditing"
            :rules="[requiredSelection]"
            :items="textFormList"
            :value="ishlNumberValue(ishlNumber)"
            @change="updateIshlNumber"
            item-text="text"
            item-value="value"
            outlined
            multiple
            chips
            small-chips
            deletable-chips
            label="官報公示番号（安衛法番号）・安衛法番号 / ISHL Number・ISHA Number"
            hide-details
          />
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-checkbox
            v-model="isMaterialConcentrationSecret"
            label="含有量が非公開または不明の場合はチェック"
            color="primary"
          />
        </v-col>
      </v-row>
      <v-row v-if="!isMaterialConcentrationSecret && concentrationInequarity !== 0">
        <v-col>
          <v-select
            :readonly="!isEditing"
            :rules="[required]"
            :items="concentrationInequarityList"
            :value="concentrationInequarity"
            @input="updateConcentrationInequarity"
            name="concentrationInequarity"
            label="重量%・含有割合・含有量・濃度 / Concentration・Content %"
            outlined
            hide-details
          />
        </v-col>
        <v-col v-if="showInequalityMin(concentrationInequarity)">
          <v-text-field
            :readonly="!isEditing"
            :rules="[isFloat]"
            :value="concentrationMin"
            @input="updateConcentrationMin"
            outlined
            type="number"
            hide-details
            :label="concentrationInequarity == 1 ? '値' : '最小値'"
            :suffix="concentrationUnit + ' ' + inequalityMin(concentrationInequarity)"
          ></v-text-field>
        </v-col>
        <v-col v-if="showInequalityMax(concentrationInequarity)">
          <v-text-field
            :readonly="!isEditing"
            :rules="[isFloat]"
            :value="concentrationMax"
            @input="updateConcentrationMax"
            outlined
            type="number"
            hide-details
            label="最大値"
            :suffix="concentrationUnit + ' ' + inequalityMax(concentrationInequarity)"
          ></v-text-field>
        </v-col>
        <v-col>
          <v-combobox
            :readonly="!isEditing"
            :items="concentrationUnitList"
            :rules="[required]"
            :value="concentrationUnit"
            @change="updateConcentrationUnit"
            label="単位"
            outlined
            hide-details
          />
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { PropType, onMounted, reactive, ref, watch } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import {
SdsSection3Cas,
SdsSection3Material,
} from '@/interfaces/model/general/sds';
import { NewSdsSection3Material } from '@/lib/constructor/model/general/sds';
import {
concentrationInequarityList,
concentrationUnitList,
textFormList,
} from '@/lib/formItem';

import {
isFloat,
isNumberAndAlphabetsAndHyphenArray,
required,
requiredSelection,
} from '@/lib/rule';

const props = defineProps({
  isEditing: {
    type: Boolean,
    required: true,
  },
  isValid: {
    type: Boolean,
    required: true,
  },
  sdsId: {
    type: String,
    required: true,
  },
  sdsSection3Id: {
    type: Number,
    required: true,
  },
  concentrationInequarity: {
    type: Number,
    required: true,
  },
  materialName: {
    type: String,
    required: true,
  },
  casList: {
    type: Array as PropType<Array<SdsSection3Cas>>,
    required: true,
  },
  encsNumber: {
    type: String,
    required: true,
  },
  ishlNumber: {
    type: String,
    required: true,
  },
  concentration: {
    type: String,
    required: true,
  },
  concentrationMin: {
    type: Number,
    required: false,
  },
  concentrationMax: {
    type: Number,
    required: false,
  },
  concentrationInequaritySignMin: {
    type: String,
    required: true,
  },
  concentrationInequaritySignMax: {
    type: String,
    required: true,
  },
  concentrationUnit: {
    type: String,
    required: true,
  },
});

const isMaterialConcentrationSecret = ref<boolean>(false);
const form = ref<any | null>(null);
const updatedMaterial = reactive<SdsSection3Material>({...NewSdsSection3Material});

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:materialName', data: string): void;
  (e: 'update:casList', data: Array<SdsSection3Cas>): void;
  (e: 'update:encsNumber', data: string): void;
  (e: 'update:ishlNumber', data: string): void;
  (e: 'update:concentrationInequaritySignMin', data: string): void;
  (e: 'update:concentrationInequaritySignMax', data: string): void;
  (e: 'update:concentrationMin', data: number | null): void;
  (e: 'update:concentrationMax', data: number | null): void;
  (e: 'update:concentrationUnit', data: string): void;
  (e: 'update:concentrationInequarity', data: number): void;
}>();

const bindCas = (casList: Array<SdsSection3Cas>): Array<string> => {
  return casList.map((x: SdsSection3Cas) => {
    return x.cas_number;
  });
};

const showInequalityMin = (concentrationInequarityMin: number): boolean => {
  switch (concentrationInequarityMin) {
    case 1:
      return true;
    case 2:
      return true;
    case 3:
      return true;
    case 4:
      return false;
    case 5:
      return false;
    case 6:
      return true;
    case 7:
      return true;
    case 8:
      return true;
    case 9:
      return true;
    default:
      return false;
  }
};

const showInequalityMax = (concentrationInequarityMax: number): boolean => {
  switch (concentrationInequarityMax) {
    case 1:
      return false;
    case 2:
      return false;
    case 3:
      return false;
    case 4:
      return true;
    case 5:
      return true;
    case 6:
      return true;
    case 7:
      return true;
    case 8:
      return true;
    case 9:
      return true;
    default:
      return false;
  }
};

const inequalityMin = (inequarityMin: number): string => {
  switch (inequarityMin) {
    case 1:
      return 'と等しい';
    case 2:
      return '以上';
    case 3:
      return 'より大きい';
    case 4:
      return '';
    case 5:
      return '';
    case 6:
      return '以上';
    case 7:
      return '以上';
    case 8:
      return 'より大きい';
    case 9:
      return 'より大きい';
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
      return '以下';
    case 5:
      return '未満';
    case 6:
      return '以下';
    case 7:
      return '未満';
    case 8:
      return '以下';
    case 9:
      return '未満';
    default:
      return '';
  }
};

const encsNumberValue = (encsNumber: string): Array<string> => {
  return encsNumber.split('|').filter((x) => x != '');
};

const ishlNumberValue = (ishlNumber: string): Array<string> => {
  return ishlNumber.split('|').filter((x) => x != '');
};

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateMaterialName = (e: string): void => {
  emits('update:materialName', e);
};

const updateEncsNumber = (e: Array<string | FormItem>): void => {
  const encsList = e.map((item) => {
    if (typeof item == 'string') {
      return item;
    } else {
      return String(item.value);
    }
  });

  emits('update:encsNumber' ,encsList.join('|'));
};

const updateIshlNumber = (e: Array<string | FormItem>): void => {
  const ishlList = e.map((item) => {
    if (typeof item == 'string') {
      return item;
    } else {
      return String(item.value);
    }
  });

  emits('update:ishlNumber' ,ishlList.join('|'));
};

const updateConcentrationMin = (e: string | null): void => {
  let concentrationMin: number | null = null;
  if (!!e) {
    concentrationMin = Number(e);
  }
  emits('update:concentrationMin', concentrationMin);
};

const updateConcentrationMax = (e: string | null): void => {
  let concentrationMax: number | null = null;
  if (!!e) {
    concentrationMax = Number(e);
  }
  emits('update:concentrationMax' ,concentrationMax);
};

const updateConcentrationUnit = (e: null | string | FormItem): void => {
  emits('update:concentrationUnit' ,e?.value ?? e ?? '');
};

const updateConcentrationInequarity = (e: number): void => {
  emits('update:concentrationInequarity' ,e);
};

const updateCas = (e: Array<string | FormItem>) => {
  const casList: Array<SdsSection3Cas> = e.map((i: string | FormItem) => {
    return {
      id: 0,
      cas_number: i?.value ?? i,
      sds_id: props.sdsId,
      sds_section3_material_id: props.sdsSection3Id,
      created_at: '',
      updated_at: '',
      deleted_at: null,
    };
  });
  
  emits('update:casList', casList);
};

watch(isMaterialConcentrationSecret, (next, prev) => {
  if (next) {
    updatedMaterial.concentration_min = null;
    updatedMaterial.concentration_max = null;
    updatedMaterial.concentration_inequarity_sign_max = '=';
    updatedMaterial.concentration_inequarity_sign_min = '=';
  } else {
    updatedMaterial.concentration_min = 0;
    updatedMaterial.concentration_max = 0;
    updatedMaterial.concentration_inequarity_sign_max = '=';
    updatedMaterial.concentration_inequarity_sign_min = '=';
  }
});

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
  if (props.concentrationMin == null && props.concentrationMax == null) {
    isMaterialConcentrationSecret.value = true;
  } else {
    isMaterialConcentrationSecret.value = false;
  }
});
</script>
