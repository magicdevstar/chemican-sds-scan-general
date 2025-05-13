<template>
  <v-form ref="form" :value="isValid" @input="updateIsValid">
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col>
          <v-text-field
            :readonly="!isEditing"
            :rules="[required]"
            :value="materialName"
            :label="$t(sharedMessages.chemicalName)"
            outlined
            hide-details
            @input="updateMaterialName"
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
            item-text="text"
            item-value="value"
            hide-details
            :label="$t(sharedMessages.casNumberLong)"
            outlined
            multiple
            chips
            small-chips
            deletable-chips
            @change="updateCas"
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
            item-text="text"
            item-value="value"
            outlined
            multiple
            chips
            small-chips
            deletable-chips
            :label="$t(m.encsNumber)"
            hide-details
            @change="updateEncsNumber"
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
            item-text="text"
            item-value="value"
            outlined
            multiple
            chips
            small-chips
            deletable-chips
            :label="$t(m.ishlNumber)"
            hide-details
            @change="updateIshlNumber"
          />
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-checkbox
            v-model="isImpurityConcentrationSecret"
            :label="$t(m.concentrationSecret)"
            color="primary"
            @change="updateIsImpurityConcentrationSecret"
          />
        </v-col>
      </v-row>
      <v-row style="margin-top: 0px">
        <v-col style="padding-top: 0px">
          <v-checkbox
            v-model="isNotStated"
            style="margin-top: 0px"
            :label="$t(m.sdsNotStated)"
            color="primary"
            @change="updateIsStated"
          />
        </v-col>
      </v-row>
      <v-row v-if="concentrationInequalitySign !== 0">
        <v-col>
          <v-select
            :readonly="!isEditing"
            :rules="[required]"
            :items="getConcentrationInequalityList()"
            :value="concentrationInequalitySign"
            name="concentrationInequality"
            :label="$t(m.concentration)"
            outlined
            hide-details
            class="concentrationInequalitySelect"
            @input="updateConcentrationInequalitySign"
          />
        </v-col>
        <v-col v-if="showInequalityMin(concentrationInequalitySign)">
          <v-text-field
            :readonly="!isEditing"
            :rules="[isFloat]"
            :value="concentrationMin"
            outlined
            type="number"
            hide-details
            :label="
              concentrationInequalitySign == 1 ? $t(m.value) : $t(m.minValue)
            "
            :suffix="
              concentrationUnit +
              ' ' +
              inequalityMin(concentrationInequalitySign)
            "
            @input="updateConcentrationMin"
          ></v-text-field>
        </v-col>
        <v-col v-if="showInequalityMax(concentrationInequalitySign)">
          <v-text-field
            :readonly="!isEditing"
            :rules="[isFloat]"
            :value="concentrationMax"
            outlined
            type="number"
            hide-details
            :label="$t(m.maxValue)"
            :suffix="
              concentrationUnit +
              ' ' +
              inequalityMax(concentrationInequalitySign)
            "
            @input="updateConcentrationMax"
          ></v-text-field>
        </v-col>
        <v-col>
          <v-combobox
            :readonly="!isEditing"
            :items="concentrationUnitList"
            :rules="[required]"
            :value="concentrationUnit"
            :label="$t(sharedMessages.unit)"
            outlined
            hide-details
            @change="updateConcentrationUnit"
          />
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { PropType, onMounted, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';

import { FormItem } from '@/interfaces/lib/model';
import { SdsSection3ImpurityCas } from '@/interfaces/model/general/sds';
import {
  getConcentrationInequalityList,
  concentrationUnitList,
  textFormList,
} from '@/lib/formItem';

import {
  isFloat,
  isNumberAndAlphabetsAndHyphenArray,
  required,
  requiredSelection,
} from '@/lib/rule';
import { VForm } from 'vuetify/lib/components';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  encsNumber:
    '官報公示番号・官報公示番号（化審法）・化審法番号 / ENCS Number・CSCL Number',
  ishlNumber:
    '官報公示番号（安衛法番号）・安衛法番号 / ISHL Number・ISHA Number',
  concentrationSecret: '含有量が非公開または不明の場合はチェック',
  sdsNotStated: 'SDS記載なし',
  concentration: '重量%・含有割合・含有量・濃度 / Concentration・Content %',
  value: '値',
  minValue: '最小値',
  maxValue: '最大値',
});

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
  sdsSection3ImpurityMaterialId: {
    type: Number,
    required: true,
  },
  materialName: {
    type: String,
    required: true,
  },
  casList: {
    type: Array as PropType<Array<SdsSection3ImpurityCas>>,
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
  isStated: {
    type: Boolean,
    required: true,
  },
  concentration: {
    type: String,
    required: true,
  },
  concentrationMin: {
    type: Number,
    required: false,
    default: null,
  },
  concentrationMax: {
    type: Number,
    required: false,
    default: null,
  },
  concentrationInequalitySign: {
    type: Number,
    required: true,
  },
  concentrationUnit: {
    type: String,
    required: true,
  },
});

const isImpurityConcentrationSecret = ref<boolean>(false);
const isNotStated = ref<boolean>(!props.isStated);
const form = ref<InstanceType<typeof VForm> | null>(null);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:materialName', data: string): void;
  (e: 'update:casList', data: Array<SdsSection3ImpurityCas>): void;
  (e: 'update:encsNumber', data: string): void;
  (e: 'update:ishlNumber', data: string): void;
  (e: 'update:isStated', data: boolean): void;
  (e: 'update:concentrationInequalitySign', data: number): void;
  (e: 'update:concentrationMin', data: number | null): void;
  (e: 'update:concentrationMax', data: number | null): void;
  (e: 'update:concentrationUnit', data: string): void;
  (e: 'update:isImpurityConcentrationSecret', data: boolean): void;
}>();

const bindCas = (casList: Array<SdsSection3ImpurityCas>): Array<string> => {
  return casList.map((x: SdsSection3ImpurityCas) => {
    return x.cas_number;
  });
};

const showInequalityMin = (concentrationInequalitySign: number): boolean => {
  switch (concentrationInequalitySign) {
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

const showInequalityMax = (concentrationInequalitySign: number): boolean => {
  switch (concentrationInequalitySign) {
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

const inequalityMin = (concentrationInequalitySign: number): string => {
  switch (concentrationInequalitySign) {
    case 1:
      return $t(sharedMessages.equal);
    case 2:
      return $t(sharedMessages.greaterThanOrEqual);
    case 3:
      return $t(sharedMessages.greaterThan);
    case 4:
      return '';
    case 5:
      return '';
    case 6:
      return $t(sharedMessages.greaterThanOrEqual);
    case 7:
      return $t(sharedMessages.greaterThanOrEqual);
    case 8:
      return $t(sharedMessages.greaterThan);
    case 9:
      return $t(sharedMessages.greaterThan);
    default:
      return '';
  }
};

const inequalityMax = (concentrationInequalitySign: number): string => {
  switch (concentrationInequalitySign) {
    case 1:
      return '';
    case 2:
      return '';
    case 3:
      return '';
    case 4:
      return $t(sharedMessages.lessThanOrEqual);
    case 5:
      return $t(sharedMessages.lessThan);
    case 6:
      return $t(sharedMessages.lessThanOrEqual);
    case 7:
      return $t(sharedMessages.lessThan);
    case 8:
      return $t(sharedMessages.lessThanOrEqual);
    case 9:
      return $t(sharedMessages.lessThan);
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

const updateIsStated = (e: boolean): void => {
  emits('update:isStated', !e);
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

  emits('update:encsNumber', encsList.join('|'));
};

const updateIshlNumber = (e: Array<string | FormItem>): void => {
  const ishlList = e.map((item) => {
    if (typeof item == 'string') {
      return item;
    } else {
      return String(item.value);
    }
  });

  emits('update:ishlNumber', ishlList.join('|'));
};

const updateConcentrationMin = (e: string | null): void => {
  let concentrationMin: number | null = null;
  if (e) {
    concentrationMin = Number(e);
  }
  emits('update:concentrationMin', concentrationMin);
};

const updateConcentrationMax = (e: string | null): void => {
  let concentrationMax: number | null = null;
  if (e) {
    concentrationMax = Number(e);
  }
  emits('update:concentrationMax', concentrationMax);
};

const updateConcentrationUnit = (e: null | string | FormItem): void => {
  emits('update:concentrationUnit', e?.value ?? e ?? '');
};

const updateConcentrationInequalitySign = (e: number): void => {
  emits('update:concentrationInequalitySign', e);
};

const updateCas = (e: Array<string | FormItem>) => {
  const casList: Array<SdsSection3ImpurityCas> = e.map(
    (i: string | FormItem) => {
      return {
        id: 0,
        cas_number: i?.value ?? i,
        sds_id: props.sdsId,
        sds_section3_impurity_material_id: props.sdsSection3ImpurityMaterialId,
        created_at: '',
        updated_at: '',
        deleted_at: null,
      };
    }
  );

  emits('update:casList', casList);
};

const updateIsImpurityConcentrationSecret = (e: boolean): void => {
  if (e) {
    updateConcentrationMin(null);
    updateConcentrationMax(null);
    updateConcentrationUnit('');
    updateConcentrationInequalitySign(0);
  } else {
    updateConcentrationMin(0);
    updateConcentrationMax(0);
    updateConcentrationUnit('%');
    updateConcentrationInequalitySign(1);
  }
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
  if (props.concentrationInequalitySign == 0) {
    isImpurityConcentrationSecret.value = true;
  } else {
    isImpurityConcentrationSecret.value = false;
  }
});
</script>

<style scoped lang="scss">
.concentrationInequalitySelect {
  ::v-deep {
    legend {
      max-width: 262px !important;
    }
  }
}
</style>
