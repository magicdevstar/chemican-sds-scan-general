<template>
  <div>
    <v-data-table
      :headers="headerSection3"
      :items="section3.material_list"
      :items-per-page="section3.material_list.length || 1"
      hide-default-footer
      no-data-text="データが登録されていません"
      data-cy="sds_table_section3_admin_section3_data-table"
      class="pa-5"
    >
      <template v-slot:item.materialName="{ item }">
        <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
          {{ item.material_name }}
        </span>
      </template>
      <template v-slot:item.casNumber="{ item }">
        <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
          {{
            item.cas_list
              .map((x) => x.cas_number)
              .join(', ')
          }}
        </span>
      </template>
      <template v-slot:item.encsNumber="{ item }">
        <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
          {{ item.encs_number.replace("|", ", ") }}
        </span>
      </template>
      <template v-slot:item.ishlNumber="{ item }">
        <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
          {{ item.ishl_number.replace("|", ", ") }}
        </span>
      </template>
      <template v-slot:item.concentration="{ item }">
        <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
          {{ concentrationText(item) }}
        </span>
      </template>
      <template v-slot:item.action="{ item, index }" v-if="isEditing">
        <v-btn
          @click="
            section3Index = index;
            openEditSection3MaterialModal();
            bindUpdatedMaterial(item);
            bindMaterialInequality(item);
          "
          :disabled="!isEditing || !!item.deleted_at"
          x-small
          fab
          depressed
          outlined
          color="primary"
          class="mr-2"
        >
          <v-icon>mdi-pencil</v-icon>
        </v-btn>
        <v-btn
          v-if="!!item.deleted_at"
          @click="
            openRescueSection3Modal();
            section3Index = index;
          "
          :disabled="!isEditing"
          x-small
          fab
          depressed
          outlined
          color="primary"
        >
          <v-icon>mdi-delete-clock-outline</v-icon>
        </v-btn>
        <v-btn
          v-else
          @click="
            openDeleteSection3Modal();
            section3Index = index;
          "
          :disabled="!isEditing"
          x-small
          fab
          depressed
          outlined
          color="error"
        >
          <v-icon>mdi-delete</v-icon>
        </v-btn>
      </template>
      <template v-slot:foot v-if="isEditing">
        <tr>
          <td colspan="7">
            <v-btn
              block
              outlined
              color="primary"
              width="100%"
              @click="openAddSection3MaterialModal"
            >
              <v-icon> mdi-plus </v-icon>成分情報を追加
            </v-btn>
          </td>
        </tr>
      </template>
    </v-data-table>
    <v-dialog v-if="isEditing && modalDeleteSection3" v-model="modalDeleteSection3" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          本当に削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text class="mt-5">
          「削除する」をクリックすると、選択されたデータに削除フラグを付与します。<br />
          成分名: {{ section3.material_list[section3Index].material_name }}
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteSection3();
              closeDeleteSection3Modal();
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteSection3Modal">
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing && modalRescueSection3" v-model="modalRescueSection3" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          削除フラグを取り消しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text class="mt-5">
          「削除フラグを取り消す」をクリックすると、選択されたデータに削除フラグを付与します。<br />
          成分名: {{ section3.material_list[section3Index].material_name }}
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueSection3Modal">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueSection3();
              closeRescueSection3Modal();
            "
          >
            削除フラグを取り消す
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing && modalAddSection3Material" v-model="modalAddSection3Material" width="1200">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          データを入力してください
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection3MaterialForm
            :isEditing="isEditing"
            :isValid.sync="isValidAddForm"
            :sdsId="newMaterial.sds_id"
            :sdsSection3Id="newMaterial.sds_section3_id"
            :materialName.sync="newMaterial.material_name"
            :casList.sync="newMaterial.cas_list"
            :encsNumber.sync="newMaterial.encs_number"
            :ishlNumber.sync="newMaterial.ishl_number"
            :concentration.sync="newMaterial.concentration"
            :concentrationMin.sync="newMaterial.concentration_min"
            :concentrationMax.sync="newMaterial.concentration_max"
            :concentrationInequaritySignMin.sync="newMaterial.concentration_inequarity_sign_min"
            :concentrationInequaritySignMax.sync="newMaterial.concentration_inequarity_sign_max"
            :concentrationUnit.sync="newMaterial.concentration_unit"
            :concentrationInequarity.sync="newConcentrationInequarity"
          />
        </template>
        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="closeAddSection3MaterialModal"
          >
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidAddForm"
            @click="
              addMaterial();
              clearNewMaterial();
              closeAddSection3MaterialModal();
            "
            color="primary"
            text
          >
            追加する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing && modalEditSection3Material" v-model="modalEditSection3Material" width="1200">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          編集を行なってください
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection3MaterialForm
            :isEditing="isEditing"
            :isValid.sync="isValidUpdateForm"
            :sdsId="updatedMaterial.sds_id"
            :sdsSection3Id="updatedMaterial.sds_section3_id"
            :materialName.sync="updatedMaterial.material_name"
            :casList.sync="updatedMaterial.cas_list"
            :encsNumber.sync="updatedMaterial.encs_number"
            :ishlNumber.sync="updatedMaterial.ishl_number"
            :concentration.sync="updatedMaterial.concentration"
            :concentrationMin.sync="updatedMaterial.concentration_min"
            :concentrationMax.sync="updatedMaterial.concentration_max"
            :concentrationInequaritySignMin.sync="updatedMaterial.concentration_inequarity_sign_min"
            :concentrationInequaritySignMax.sync="updatedMaterial.concentration_inequarity_sign_max"
            :concentrationUnit.sync="updatedMaterial.concentration_unit"
            :concentrationInequarity.sync="concentrationInequarity"
          />
        </template>
        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="closeEditSection3MaterialModal"
          >
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidUpdateForm"
            @click="
              updateMaterial(updatedMaterial, section3Index);
              closeEditSection3MaterialModal();
            "
            color="primary"
            text
          >
            変更する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { cloneDeep } from 'lodash';
import { DateTime } from 'luxon';
import { PropType, ref, reactive, onMounted } from 'vue';

import { formatInequality } from '@/lib/formatter';
import {
  SdsProduct,
  SdsSection3,
  SdsSection3Material,
} from '@/interfaces/model/general/sds';
import { NewSdsSection3Material } from '@/lib/constructor/model/general/sds';

import SdsSection3MaterialForm from '@/views/components/views/sds/SdsSection3MaterialForm.vue';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  section3: {
    type: Object as PropType<SdsSection3>,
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
});

const headerSection3 = [
  { text: '化学物質', value: 'materialName', sortable: false },
  { text: 'CAS番号', value: 'casNumber', sortable: false },
  { text: '化審法番号', value: 'encsNumber', sortable: false },
  { text: '安衛法番号', value: 'ishlNumber', sortable: false },
  { text: '含有割合・含有量・濃度', value: 'concentration', sortable: false },
  { text: '', value: 'action', sortable: false },
];

const isNewMaterialConcentrationSecret = ref<boolean>(false);
const isMaterialConcentrationSecret = ref<boolean>(false);
const isValidUpdateForm = ref<boolean>(false);
const isValidAddForm = ref<boolean>(false);
const form = ref<any | null>(null);
const concentrationInequarity = ref<number>(1);
const newConcentrationInequarity = ref<number>(1);
const section3Index = ref<number>(0);
const modalAddSection3Material = ref<boolean>(false);
const modalRescueSection3 = ref<boolean>(false);
const modalDeleteSection3 = ref<boolean>(false);
const modalEditSection3 = ref<boolean>(false);
const modalEditSection3Material = ref<boolean>(false);
const newMaterial = reactive<SdsSection3Material>({
  ...cloneDeep(NewSdsSection3Material),
  sds_id: props.section3.sds_id,
  sds_section3_id: props.section3.id,
  concentration_unit: '%',
});
const updatedComposition = ref<string>('');
const updatedMaterial = reactive<SdsSection3Material>({...NewSdsSection3Material});

const openAddSection3MaterialModal = (): void => {
  modalAddSection3Material.value = true;
};

const closeAddSection3MaterialModal = (): void => {
  modalAddSection3Material.value = false;
};

const openDeleteSection3Modal = (): void => {
  modalDeleteSection3.value = true;
};

const closeDeleteSection3Modal = (): void => {
  modalDeleteSection3.value = false;
};

const openRescueSection3Modal = (): void => {
  modalRescueSection3.value = true;
};

const closeRescueSection3Modal = (): void => {
  modalRescueSection3.value = false;
};

const openEditSection3MaterialModal = (): void => {
  modalEditSection3Material.value = true;
};

const closeEditSection3MaterialModal = (): void => {
  modalEditSection3Material.value = false;
};

const emits = defineEmits<{
  (e: 'update:section3', data: SdsSection3): void;
  (e: 'update:products', data: Array<SdsProduct>): void;
}>();

const bindUpdatedMaterial = (material: SdsSection3Material): void => {
  updatedMaterial.id = material.id;
  updatedMaterial.sds_id = material.sds_id;
  updatedMaterial.sds_section3_id = material.sds_section3_id;
  updatedMaterial.material_name = material.material_name;
  updatedMaterial.concentration = material.concentration;
  updatedMaterial.concentration_inequarity_sign_min = material.concentration_inequarity_sign_min;
  updatedMaterial.concentration_inequarity_sign_max = material.concentration_inequarity_sign_max;
  updatedMaterial.concentration_min = material.concentration_min;
  updatedMaterial.concentration_max = material.concentration_max;
  updatedMaterial.concentration_unit = material.concentration_unit;
  updatedMaterial.encs_number = material.encs_number;
  updatedMaterial.ishl_number = material.ishl_number;
  updatedMaterial.cas_list = material.cas_list;
  updatedMaterial.deleted_at = material.deleted_at;

  isMaterialConcentrationSecret.value = material.concentration_min == null && material.concentration_max == null;
};

const concentrationText = (material: SdsSection3Material): string => {
  let text = '';

  if (material.concentration_min == null && material.concentration_max == null) {
    text += '非公開';
  } else if (material.concentration_inequarity_sign_min === '=') {
    text += material.concentration_min + material.concentration_unit + 'と等しい';
  } else {
    text += material.concentration_min + material.concentration_unit + formatInequality(material.concentration_inequarity_sign_min) + material.concentration_max + material.concentration_unit + formatInequality(material.concentration_inequarity_sign_max)
  };

  return text;
};

const bindMaterialInequality = (material: SdsSection3Material) => {
  switch (material.concentration_inequarity_sign_min) {
    case '=':
      concentrationInequarity.value = 1;
      break;
    case '≧':
      switch (material.concentration_inequarity_sign_max) {
        case '≦':
          concentrationInequarity.value = 6;
          break;
        case '<':
          concentrationInequarity.value = 7;
          break;
        default:
          concentrationInequarity.value = 1;
          break;
      }
      break;
    case '>':
      switch (material.concentration_inequarity_sign_max) {
        case '≦':
          concentrationInequarity.value = 8;
          break;
        case '<':
          concentrationInequarity.value = 9;
          break;
        default:
          concentrationInequarity.value = 1;
          break;
      }
      break;
    default:
      concentrationInequarity.value = 1;
      break;
  }
};

const clearNewMaterial = (): void => {
  newMaterial.material_name = '';
  newMaterial.concentration = '';
  newMaterial.concentration_inequarity_sign_min = '=';
  newMaterial.concentration_inequarity_sign_max = '=';
  newMaterial.concentration_min = 0;
  newMaterial.concentration_max = 0;
  newMaterial.concentration_unit = '%';
  newMaterial.encs_number = '';
  newMaterial.ishl_number = '';
  newMaterial.cas_list = [];
  newMaterial.deleted_at = null;
};

const updateMaterial = (material: SdsSection3Material, index: number): void => {
  const section3 = { ...props.section3 };
  section3.material_list[index].id = material.id;
  section3.material_list[index].sds_id = material.sds_id;
  section3.material_list[index].sds_section3_id = material.sds_section3_id;
  section3.material_list[index].material_name = material.material_name;
  section3.material_list[index].concentration = material.concentration;
  section3.material_list[index].concentration_inequarity_sign_min = material.concentration_inequarity_sign_min;
  section3.material_list[index].concentration_inequarity_sign_max = material.concentration_inequarity_sign_max;
  section3.material_list[index].concentration_min = material.concentration_min;
  section3.material_list[index].concentration_max = material.concentration_max;
  section3.material_list[index].concentration_unit = material.concentration_unit;
  section3.material_list[index].encs_number = material.encs_number;
  section3.material_list[index].ishl_number = material.ishl_number;
  section3.material_list[index].cas_list = material.cas_list;
  section3.material_list[index].deleted_at = material.deleted_at;

  emits('update:section3', section3);
};

const rescueSection3 = (): void => {
  const data = props.section3;
  data.material_list[section3Index.value].deleted_at = null;
  for (const cas of data.material_list[section3Index.value].cas_list) {
    cas.deleted_at = null;
  }

  emits('update:section3', data);
};

const deleteSection3 = (): void => {
  const data = props.section3;
  data.material_list[section3Index.value].deleted_at = DateTime.utc().toString();
  for (const cas of data.material_list[section3Index.value].cas_list) {
    cas.deleted_at = DateTime.utc().toString();
  }

  emits('update:section3', data);
};

const addMaterial = (): void => {
  const updatedData = structuredClone(props.section3);
  switch (newConcentrationInequarity.value) {
    case 1:
      newMaterial.concentration_inequarity_sign_min = '=';
      newMaterial.concentration_inequarity_sign_max = '=';
      newMaterial.concentration_max = newMaterial.concentration_min;
      break
    case 2:
      newMaterial.concentration_inequarity_sign_min = '≧';
      newMaterial.concentration_inequarity_sign_max = '≦';
      newMaterial.concentration_max = 100;
      break
    case 3:
      newMaterial.concentration_inequarity_sign_min = '>';
      newMaterial.concentration_inequarity_sign_max = '≦';
      newMaterial.concentration_max = 100;
      break
    case 4:
      newMaterial.concentration_inequarity_sign_min = '≧';
      newMaterial.concentration_inequarity_sign_max = '≦';
      newMaterial.concentration_min = 0;
      break
    case 5:
      newMaterial.concentration_inequarity_sign_min = '≧';
      newMaterial.concentration_inequarity_sign_max = '<';
      newMaterial.concentration_min = 0;
      break
    case 6:
      newMaterial.concentration_inequarity_sign_min = '≧';
      newMaterial.concentration_inequarity_sign_max = '≦';
      break
    case 7:
      newMaterial.concentration_inequarity_sign_min = '≧';
      newMaterial.concentration_inequarity_sign_max = '<';
      break
    case 8:
      newMaterial.concentration_inequarity_sign_min = '>';
      newMaterial.concentration_inequarity_sign_max = '≦';
      break
    case 9:
      newMaterial.concentration_inequarity_sign_min = '>';
      newMaterial.concentration_inequarity_sign_max = '<';
      break
    default:
      newMaterial.concentration_inequarity_sign_min = '=';
      newMaterial.concentration_inequarity_sign_max = '=';
      break
  }
  if (isNewMaterialConcentrationSecret.value) {
    newMaterial.concentration_min = null;
    newMaterial.concentration_max = null;
  }

  updatedData.material_list.push(structuredClone(newMaterial));
  emits('update:section3', updatedData);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
