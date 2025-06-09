<template>
  <v-form ref="form" :value="isValid" @input="updateIsValid">
    <v-container class="px-5">
      <v-row>
        <v-col cols="12">
          <v-combobox
            v-model="selectedSection3Material"
            :readonly="!isEditing"
            :items="section3MaterialDropdownItems"
            :label="$t(sharedMessages.materialName)"
            outlined
            clearable
            class="sds-input"
            :disabled="section3MaterialDropdownItems.length === 0"
            data-cy="sds__section15--new-material"
            @change="onSection3MaterialChange"
          />
          <!-- CAS Combobox -->
          <v-combobox
            v-model="cas"
            :readonly="!isEditing"
            :items="casFormItems"
            :disabled="!selectedSection3Material"
            :label="$t(sharedMessages.casNumberLong)"
            outlined
            multiple
            chips
            small-chips
            deletable-chips
            class="sds-input"
            data-cy="sds__section15--new-cas"
          />
          <v-select
            :readonly="!isEditing"
            :value="applicable"
            :items="getSection15TypeList()"
            :label="$t(sharedMessages.type)"
            outlined
            class="sds-input"
            data-cy="sds__section15--new-applicable"
            :disabled="!selectedSection3Material"
            @input="updateApplicable"
          />

          <v-autocomplete
            :items="getLawList()"
            :value="lawId"
            :rules="[required]"
            name="law"
            :label="$t(sharedMessages.law)"
            :hint="$t(sharedMessages.selectionHint)"
            outlined
            :search-input.sync="searchLawValue"
            class="sds-input"
            data-cy="sds__section15--new-law"
            :disabled="!selectedSection3Material"
            @input="updateLawId"
            @change="searchLawValue = ''"
          />

          <v-autocomplete
            :items="selectedLawRegulation1List"
            :value="regulation1Id"
            name="regulation1"
            :label="$t(sharedMessages.regulationCount, { count: 1 })"
            :hint="$t(sharedMessages.selectionHint)"
            outlined
            clearable
            :search-input.sync="searchRegulation1Value"
            class="sds-input"
            data-cy="sds__section15--new-law"
            :disabled="!selectedSection3Material"
            @input="updateRegulation1Id"
            @click:clear="updateRegulation1Id(RegulationId.DEFAULT.value)"
            @change="searchRegulation1Value = ''"
          />

          <v-autocomplete
            :items="selectedLawRegulation2List"
            :value="regulation2Id"
            name="regulation2"
            :label="$t(sharedMessages.regulationCount, { count: 2 })"
            :hint="$t(sharedMessages.selectionHint)"
            outlined
            clearable
            :search-input.sync="searchRegulation2Value"
            class="sds-input"
            data-cy="sds__section15--new-law"
            :disabled="!selectedSection3Material"
            @input="updateRegulation2Id"
            @click:clear="updateRegulation2Id(RegulationId.DEFAULT.value)"
            @change="searchRegulation2Value = ''"
          />

          <v-autocomplete
            :items="selectedLawRegulation3List"
            :value="regulation3Id"
            name="regulation3"
            :label="$t(sharedMessages.regulationCount, { count: 3 })"
            :hint="$t(sharedMessages.selectionHint)"
            outlined
            clearable
            :search-input.sync="searchRegulation3Value"
            class="sds-input"
            data-cy="sds__section15--new-law"
            :disabled="!selectedSection3Material"
            @input="updateRegulation3Id"
            @click:clear="updateRegulation3Id(RegulationId.DEFAULT.value)"
            @change="searchRegulation3Value = ''"
          />

          <v-autocomplete
            :items="selectedLawRegulation4List"
            :value="regulation4Id"
            name="regulation4"
            :label="$t(sharedMessages.regulationCount, { count: 4 })"
            :hint="$t(sharedMessages.selectionHint)"
            outlined
            clearable
            :search-input.sync="searchRegulation4Value"
            class="sds-input"
            data-cy="sds__section15--new-law"
            :disabled="!selectedSection3Material"
            @input="updateRegulation4Id"
            @click:clear="updateRegulation4Id(RegulationId.DEFAULT.value)"
            @change="searchRegulation4Value = ''"
          />
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { computed, onMounted, ref, watch, PropType } from 'vue';
import type { FormItem } from '@/lib/formItem';
import type { SdsSection3Material } from '@/interfaces/model/general/sds';

import {
  getSection15TypeList,
  getLawList,
  getRegulation1List,
  getRegulation2List,
  getRegulation3List,
  getRegulation4List,
} from '@/lib/formItem';
import { required } from '@/lib/rule';
import { RegulationId } from '@/lib/enum';
import { VForm } from 'vuetify/lib/components';
import sharedMessages from '@/lib/shared-messages';

import { SdsSection15Material } from '@/interfaces/model/general/sds';
import { SdsSection15Cas } from '@/interfaces/model/general/sds';

const props = defineProps({
  isValid: {
    type: Boolean,
    required: true,
  },
  isEditing: {
    type: Boolean,
    required: true,
  },
  lawId: {
    type: Number,
    required: true,
  },
  applicable: {
    type: Boolean,
    required: true,
  },
  regulation1Id: {
    type: Number,
    required: true,
  },
  regulation2Id: {
    type: Number,
    required: true,
  },
  regulation3Id: {
    type: Number,
    required: true,
  },
  regulation4Id: {
    type: Number,
    required: true,
  },
  regulation5Id: {
    type: Number,
    required: true,
  },
  section3MaterialList: {
    type: Array as PropType<Array<SdsSection3Material>>,
    required: true,
  },
  materialList: {
    type: Array as PropType<Array<SdsSection15Material>>,
    required: true,
  },
  sdsId: {
    type: Number,
    required: true,
  },
});

const form = ref<InstanceType<typeof VForm> | null>(null);

const cas = ref<Array<string>>([]);
const searchLawValue = ref<string>('');
const searchRegulation1Value = ref<string>('');
const searchRegulation2Value = ref<string>('');
const searchRegulation3Value = ref<string>('');
const searchRegulation4Value = ref<string>('');
const selectedSection3Material = ref<string | number | null>(null);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:applicable', data: boolean): void;
  (e: 'update:lawId', data: number): void;
  (e: 'update:regulation1Id', data: number): void;
  (e: 'update:regulation2Id', data: number): void;
  (e: 'update:regulation3Id', data: number): void;
  (e: 'update:regulation4Id', data: number): void;
  (e: 'update:regulation5Id', data: number): void;
}>();

const section3MaterialDropdownItems = computed(() => {
  const materialList = (props.section3MaterialList || []).filter(
    (c) => !c.deleted_at
  );
  if (materialList.length === 0) {
    return [];
  }
  return materialList.map((c) => ({
    text: c.material_name,
    value: c.id,
  }));
});

const casFormItems = computed((): Array<FormItem> => {
  if (!selectedSection3Material.value) return [];
  if (typeof selectedSection3Material.value !== 'object') return [];
  const material = props.section3MaterialList.find(
    (c) => c.id === selectedSection3Material.value.value
  );
  if (!material) return [];
  return (material.cas_list || []).map((cas) => ({
    text: cas.cas_number,
    value: cas.cas_number,
  }));
});

function onSection3MaterialChange(material: FormItem | string | null) {
  cas.value = [];
  let materialToInclude: SdsSection15Material | null = null;
  if (material && props.section3MaterialList) {
    if (typeof material === 'object') {
      const foundMaterial: SdsSection3Material | SdsSection15Material =
        props.section3MaterialList.find((c) => c.id === material.value);
      if (foundMaterial) {
        materialToInclude = createSdsSection15Material(foundMaterial);
      }
    } else if (typeof material === 'string') {
      const foundMaterial = {
        id: 0,
        sds_id: props.sdsId,
        sds_section15_id: 0,
        material_name: material,
        cas_list: [],
        created_at: '',
        updated_at: '',
        deleted_at: null,
      };
      materialToInclude = createSdsSection15Material(foundMaterial);
    }
  }
  const material_list = materialToInclude ? [materialToInclude] : [];

  emits('update:materialList', material_list);

  // Repopulate CAS field with new material's CAS numbers if available
  if (material_list && material_list[0] && material_list[0].cas_list) {
    cas.value = material_list[0].cas_list.map((c) => c.cas_number);
  }
}

const createSdsSection15Material = (
  material: SdsSection3Material | SdsSection15Material
): SdsSection15Material => {
  const normalizedCasList = (cas.value || []).map((casItem) =>
    typeof casItem === 'string' ? casItem : casItem.value || casItem.text || ''
  );

  const newCasList: SdsSection15Cas[] = normalizedCasList.map((casNumber) => ({
    id: 0,
    sds_id: material.sds_id,
    sds_section15_material_id: 0,
    cas_number: casNumber,
    created_at: '',
    updated_at: '',
    deleted_at: null,
  }));

  return {
    id: 0,
    sds_id: material.sds_id,
    sds_section15_id: 0,
    material_name: material.material_name,
    cas_list: newCasList,
    created_at: '',
    updated_at: '',
    deleted_at: null,
  };
};

// Emit updated materialList whenever CAS changes (add/delete)
watch(cas, () => {
  if (selectedSection3Material.value) {
    if (typeof selectedSection3Material.value === 'object') {
      const foundMaterial = props.section3MaterialList.find(
        (c) => c.id === selectedSection3Material.value.value
      );
      if (foundMaterial) {
        const updatedMaterial = createSdsSection15Material(foundMaterial);
        emits('update:materialList', [updatedMaterial]);
      } else {
        emits('update:materialList', []);
      }
    } else if (
      selectedSection3Material.value &&
      typeof selectedSection3Material.value === 'string'
    ) {
      const foundMaterial = {
        id: 0,
        sds_id: props.sdsId,
        sds_section15_id: 0,
        material_name: selectedSection3Material.value,
        cas_list: [],
        created_at: '',
        updated_at: '',
        deleted_at: null,
      };
      const updatedMaterial = createSdsSection15Material(foundMaterial);
      emits('update:materialList', [updatedMaterial]);
    }
  } else {
    emits('update:materialList', []);
  }
});

const selectedLawRegulation1List = computed(() => {
  const list = [
    {
      value: RegulationId.DEFAULT.value,
      text: '',
    },
    ...getRegulation1List().filter((item) => {
      return item.lawId === props.lawId;
    }),
  ];

  return list;
});

const selectedLawRegulation2List = computed(() => {
  const list = [
    {
      value: RegulationId.DEFAULT.value,
      text: '',
    },
    ...getRegulation2List().filter((item) => {
      return item.lawId === props.lawId;
    }),
  ];

  return list;
});

const selectedLawRegulation3List = computed(() => {
  const list = [
    {
      value: RegulationId.DEFAULT.value,
      text: '',
    },
    ...getRegulation3List().filter((item) => {
      return item.lawId === props.lawId;
    }),
  ];

  return list;
});

const selectedLawRegulation4List = computed(() => {
  const list = [
    {
      value: RegulationId.DEFAULT.value,
      text: '',
    },
    ...getRegulation4List().filter((item) => {
      return item.lawId === props.lawId;
    }),
  ];

  return list;
});

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateApplicable = (e: boolean): void => {
  emits('update:applicable', e);
};

const updateLawId = (e: number): void => {
  emits('update:lawId', e);
};

const updateRegulation1Id = (e: number | null): void => {
  emits('update:regulation1Id', e ?? RegulationId.DEFAULT.value);
};

const updateRegulation2Id = (e: number | null): void => {
  emits('update:regulation2Id', e ?? RegulationId.DEFAULT.value);
};

const updateRegulation3Id = (e: number | null): void => {
  emits('update:regulation3Id', e ?? RegulationId.DEFAULT.value);
};

const updateRegulation4Id = (e: number | null): void => {
  emits('update:regulation4Id', e ?? RegulationId.DEFAULT.value);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
