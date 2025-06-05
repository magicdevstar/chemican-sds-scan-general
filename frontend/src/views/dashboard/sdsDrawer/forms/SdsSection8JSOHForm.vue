<template>
  <v-form ref="form" :value="isValid" @input="updateIsValid">
    <v-container class="px-5 mt-5">
      <v-row v-for="(material, index) in filteredMaterialList" :key="index">
        <v-col>
          <v-combobox
            :readonly="!isEditing"
            :value="material.material_name"
            :items="materialFormItems"
            :label="$t(sharedMessages.chemicalName)"
            outlined
            hide-details
            @change="updateMaterialName($event, index)"
          >
            <template #prepend>
              <v-btn
                x-small
                fab
                depressed
                outlined
                color="error"
                @click="deleteMaterial(index)"
              >
                <v-icon>mdi-delete</v-icon>
              </v-btn>
            </template>
          </v-combobox>
        </v-col>
        <v-col>
          <v-combobox
            :readonly="!isEditing"
            :items="casFormItems(material)"
            :value="parseCasList(material.cas_list)"
            :disabled="!material.material_name"
            :label="$t(sharedMessages.casNumberLong)"
            outlined
            multiple
            chips
            small-chips
            deletable-chips
            hide-details
            class="sds-input"
            @change="updateCas($event, index)"
          />
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-btn
            block
            outlined
            color="primary"
            width="100%"
            @click="addMaterial"
          >
            <v-icon> mdi-plus </v-icon>{{ $t(sharedMessages.addChemical) }}
          </v-btn>
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-autocomplete
            :readonly="!isEditing"
            :items="getSection8JSOHCategoryConcentrationList()"
            :value="categoryConcentrationId"
            :label="$t(m.category)"
            outlined
            hide-details
            @change="updateCategoryConcentrationId"
          />
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-autocomplete
            :readonly="!isEditing"
            :value="categoryDustId"
            :items="getSection8JSOHCategoryDustList()"
            :label="$t(m.dustCategory)"
            outlined
            hide-details
            @input="updateCategoryDustId"
          />
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-autocomplete
            :readonly="!isEditing"
            :value="categoryDustRespirableId"
            :items="getSection8JSOHCategoryDustRespirableList()"
            :label="$t(sharedMessages.categoryDustRespirable)"
            outlined
            hide-details
            @input="updateCategoryDustRespirableId"
          />
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-text-field
            :value="concentration"
            :rules="[isFloatOrNull]"
            :label="$t(sharedMessages.ppm)"
            clearable
            outlined
            type="number"
            hide-details
            :suffix="concentrationUnit"
            @input="updateConcentration"
          ></v-text-field>
        </v-col>
        <v-col>
          <v-text-field
            :value="amount"
            :rules="[isFloatOrNull]"
            :label="$t(sharedMessages.mgPerM3)"
            clearable
            outlined
            type="number"
            hide-details
            :suffix="amountUnit"
            @input="updateAmount"
          ></v-text-field>
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-text-field
            :readonly="!isEditing"
            :value="other"
            :label="$t(sharedMessages.other)"
            outlined
            hide-details
            @input="updateOther"
          ></v-text-field>
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { now } from '@/utils/datetime';
import { computed, onMounted, PropType, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';

import { FormItem } from '@/interfaces/lib/model';
import {
  SdsSection3Material,
  SdsSection3ImpurityMaterial,
  SdsProduct,
  SdsSection8JSOHMaterial,
  SdsSection8JSOHCas,
} from '@/interfaces/model/general/sds';

import {
  getSection8JSOHCategoryDustList,
  getSection8JSOHCategoryDustRespirableList,
  getSection8JSOHCategoryConcentrationList,
  getMaterialNameList,
} from '@/lib/formItem';
import { isFloatOrNull } from '@/lib/rule';
import { VForm } from 'vuetify/lib/components';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  category: '区分 / Class',
  dustCategory: '粉塵の区分 / JSOH Dust Class',
});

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
  sdsSection8JSOHId: {
    type: Number,
    required: true,
  },
  categoryConcentrationId: {
    type: Number,
    required: true,
  },
  categoryDustId: {
    type: Number,
    required: true,
  },
  categoryDustRespirableId: {
    type: Number,
    required: true,
  },
  concentration: {
    type: Number,
    required: false,
    default: null,
  },
  concentrationUnit: {
    type: String,
    required: true,
  },
  concentrationNote: {
    type: String,
    required: true,
  },
  amount: {
    type: Number,
    required: false,
    default: null,
  },
  amountUnit: {
    type: String,
    required: true,
  },
  amountNote: {
    type: String,
    required: true,
  },
  other: {
    type: String,
    required: true,
  },
  materialList: {
    type: Array as PropType<Array<SdsSection8JSOHMaterial>>,
    required: true,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    required: true,
  },
});

const form = ref<InstanceType<typeof VForm> | null>(null);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:categoryConcentrationId', data: number): void;
  (e: 'update:categoryDustId', data: number): void;
  (e: 'update:categoryDustRespirableId', data: number): void;
  (e: 'update:concentration', data: number | null): void;
  (e: 'update:concentrationUnit', data: string): void;
  (e: 'update:concentrationNote', data: string): void;
  (e: 'update:amount', data: number | null): void;
  (e: 'update:amountUnit', data: string): void;
  (e: 'update:amountNote', data: string): void;
  (e: 'update:other', data: string): void;
  (e: 'update:materialList', data: Array<SdsSection8JSOHMaterial>): void;
}>();

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateCategoryConcentrationId = (e: number): void => {
  emits('update:categoryConcentrationId', e);
};

const updateCategoryDustId = (e: number): void => {
  emits('update:categoryDustId', e);
};

const updateCategoryDustRespirableId = (e: number): void => {
  emits('update:categoryDustRespirableId', e);
};

const updateConcentration = (e: string | null): void => {
  let concentration: number | null = null;
  if (e) {
    concentration = Number(e);
  }
  emits('update:concentration', concentration);
};

const updateAmount = (e: string | null): void => {
  let amount: number | null = null;
  if (e) {
    amount = Number(e);
  }
  emits('update:amount', amount);
};

const updateOther = (e: string): void => {
  emits('update:other', e);
};

const filteredMaterialList = computed(() => {
  return props.materialList.filter((material) => !material.deleted_at);
});

const materialFormItems = computed((): Array<FormItem> => {
  const material_names: Array<FormItem> = [...getMaterialNameList()];
  const nameSet = new Set(material_names.map((item) => item.value));

  for (const product of props.products) {
    for (const material of product.sds_section3.material_list) {
      if (!nameSet.has(material.material_name)) {
        material_names.push({
          text: material.material_name,
          value: material.material_name,
        });
        nameSet.add(material.material_name);
      }
    }
    for (const material of product.sds_section3.impurity_list) {
      if (!nameSet.has(material.material_name)) {
        material_names.push({
          text: material.material_name,
          value: material.material_name,
        });
        nameSet.add(material.material_name);
      }
    }
  }

  return material_names;
});

const casFormItems = (mat: SdsSection8JSOHMaterial): Array<FormItem> => {
  const materialList: Array<SdsSection3Material | SdsSection3ImpurityMaterial> =
    [];
  for (const product of props.products) {
    for (const material of product.sds_section3.material_list) {
      if (material.material_name === mat.material_name) {
        materialList.push(material);
      }
    }
    for (const material of product.sds_section3.impurity_list) {
      if (material.material_name === mat.material_name) {
        materialList.push(material);
      }
    }
  }

  const casList: Array<FormItem> = [];
  for (const material of materialList) {
    for (const cas of material.cas_list) {
      casList.push({
        text: cas.cas_number,
        value: cas.cas_number,
      });
    }
  }
  // Remove duplicates by CAS number that can happen because of materials and impurities
  // Both having the same CAS number
  const seen = new Set<string>();
  const uniqueCasList = casList.filter((item) => {
    if (seen.has(item.value)) return false;
    seen.add(item.value);
    return true;
  });
  return uniqueCasList;
};

const updateCas = (e: Array<string | FormItem>, index: number): void => {
  const cas = e.map((x) => x.value ?? x);
  const materialList = structuredClone(props.materialList);
  materialList[index].cas_list = cas.map((c: string) => ({
    id: 0,
    sds_id: props.sdsId,
    sds_section8_jsoh_material_id: materialList[index].id,
    cas_number: c,
    created_at: now().toISO(),
    updated_at: now().toISO(),
    deleted_at: null,
  }));

  emits('update:materialList', materialList);
};

const parseCasList = (casList: Array<SdsSection8JSOHCas>): Array<string> => {
  const cas: Array<string> = [];
  for (const c of casList) {
    cas.push(c.cas_number);
  }
  return cas;
};

const deleteMaterial = (index: number): void => {
  const materialList = structuredClone(props.materialList);
  materialList[index].deleted_at = now().toISO();
  materialList[index].cas_list.forEach((cas) => {
    cas.deleted_at = now().toISO();
  });

  emits('update:materialList', materialList);
};

const updateMaterialName = (e: string | FormItem, index: number) => {
  const materialList = structuredClone(props.materialList);
  materialList[index].material_name = e?.value ?? e;

  emits('update:materialList', materialList);
};

const addMaterial = (): void => {
  const materialList = structuredClone(props.materialList);
  materialList.push({
    id: 0,
    sds_id: props.sdsId,
    sds_section8_jsoh_id: props.sdsSection8JSOHId,
    material_name: '',
    cas_list: [],
    created_at: now().toISO(),
    updated_at: now().toISO(),
    deleted_at: null,
  });

  emits('update:materialList', materialList);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
