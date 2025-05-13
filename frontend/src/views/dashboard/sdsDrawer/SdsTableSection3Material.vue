<template>
  <div>
    <div class="text-subtitle-1 font-weight-bold mb-2 mt-4 pl-5">
      {{ $t(m.mainSection) }}
    </div>
    <v-data-table
      :headers="headerSection3"
      :items="section3.material_list"
      :items-per-page="section3.material_list.length || 1"
      hide-default-footer
      :no-data-text="$t(sharedMessages.noDataText)"
      data-cy="sds_table_section3_admin_section3_data-table"
      class="pa-5"
    >
      <template #item.materialName="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ item.material_name }}
        </span>
      </template>
      <template #item.casNumber="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ item.cas_list.map((x) => x.cas_number).join(', ') }}
        </span>
      </template>
      <template #item.encsNumber="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ item.encs_number.replace('|', ', ') }}
        </span>
      </template>
      <template #item.ishlNumber="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ item.ishl_number.replace('|', ', ') }}
        </span>
      </template>
      <template #item.concentration="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ concentrationText(item) }}
        </span>
      </template>
      <template #item.is_stated="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{
            item.is_stated
              ? $t(sharedMessages.present)
              : $t(sharedMessages.none)
          }}
        </span>
      </template>
      <template v-if="isEditing" #item.action="{ item, index }">
        <v-btn
          :disabled="!isEditing || !!item.deleted_at"
          x-small
          fab
          depressed
          outlined
          color="primary"
          class="mr-2"
          @click="
            section3Index = index;
            openEditSection3MaterialModal();
            bindUpdatedMaterial(item);
          "
        >
          <v-icon>mdi-pencil</v-icon>
        </v-btn>
        <v-btn
          v-if="!!item.deleted_at"
          :disabled="!isEditing"
          x-small
          fab
          depressed
          outlined
          color="primary"
          @click="
            openRescueSection3Modal();
            section3Index = index;
          "
        >
          <v-icon>mdi-delete-clock-outline</v-icon>
        </v-btn>
        <v-btn
          v-else
          :disabled="!isEditing"
          x-small
          fab
          depressed
          outlined
          color="error"
          @click="
            openDeleteSection3Modal();
            section3Index = index;
          "
        >
          <v-icon>mdi-delete</v-icon>
        </v-btn>
      </template>
      <template v-if="isEditing" #foot>
        <tr>
          <td colspan="7">
            <v-btn
              block
              outlined
              color="primary"
              width="100%"
              @click="openAddSection3MaterialModal"
            >
              <v-icon> mdi-plus </v-icon
              >{{ $t(sharedMessages.addComponentInfo) }}
            </v-btn>
          </td>
        </tr>
      </template>
    </v-data-table>
    <v-dialog
      v-if="isEditing && modalDeleteSection3"
      v-model="modalDeleteSection3"
      width="800"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.confirmDelete) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text class="mt-5">
          {{ $t(m.clickDeleteFlag) }}<br />
          {{ $t(sharedMessages.materialName) }}:
          {{ section3.material_list[section3Index].material_name }}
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
            {{ $t(sharedMessages.delete) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteSection3Modal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && modalRescueSection3"
      v-model="modalRescueSection3"
      width="800"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(m.confirmRescueFlag) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text class="mt-5">
          {{ $t(m.clickRescueFlag) }}<br />
          {{ $t(sharedMessages.materialName) }}:
          {{ section3.material_list[section3Index].material_name }}
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueSection3Modal">
            {{ $t(sharedMessages.back) }}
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
            {{ $t(m.rescueFlag) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && modalAddSection3Material"
      v-model="modalAddSection3Material"
      width="1200"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(m.enterData) }}
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection3MaterialForm
            :is-editing="isEditing"
            :is-valid.sync="isValidAddForm"
            :sds-id="newMaterial.sds_id"
            :sds-section3-id="newMaterial.sds_section3_id"
            :material-name.sync="newMaterial.material_name"
            :cas-list.sync="newMaterial.cas_list"
            :encs-number.sync="newMaterial.encs_number"
            :ishl-number.sync="newMaterial.ishl_number"
            :is-stated.sync="newMaterial.is_stated"
            :concentration.sync="newMaterial.concentration"
            :concentration-min.sync="newMaterial.concentration_min"
            :concentration-max.sync="newMaterial.concentration_max"
            :concentration-inequality-sign.sync="
              newMaterial.concentration_inequality_sign
            "
            :concentration-unit.sync="newMaterial.concentration_unit"
          />
        </template>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeAddSection3MaterialModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidAddForm"
            color="primary"
            text
            @click="
              addMaterial();
              closeAddSection3MaterialModal();
              clearNewMaterial();
            "
          >
            {{ $t(sharedMessages.add) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && modalEditSection3Material"
      v-model="modalEditSection3Material"
      width="1200"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection3MaterialForm
            :is-editing="isEditing"
            :is-valid.sync="isValidUpdateForm"
            :sds-id="updatedMaterial.sds_id"
            :sds-section3-id="updatedMaterial.sds_section3_id"
            :material-name.sync="updatedMaterial.material_name"
            :cas-list.sync="updatedMaterial.cas_list"
            :encs-number.sync="updatedMaterial.encs_number"
            :ishl-number.sync="updatedMaterial.ishl_number"
            :is-stated.sync="updatedMaterial.is_stated"
            :concentration.sync="updatedMaterial.concentration"
            :concentration-min.sync="updatedMaterial.concentration_min"
            :concentration-max.sync="updatedMaterial.concentration_max"
            :concentration-inequality-sign.sync="
              updatedMaterial.concentration_inequality_sign
            "
            :concentration-unit.sync="updatedMaterial.concentration_unit"
          />
        </template>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditSection3MaterialModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidUpdateForm"
            color="primary"
            text
            @click="
              updateMaterial(updatedMaterial, section3Index);
              closeEditSection3MaterialModal();
            "
          >
            {{ $t(sharedMessages.change) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { cloneDeep } from 'lodash';
import { now } from '@/utils/datetime';
import { PropType, ref, reactive, onMounted } from 'vue';
import { defineMessages } from '@/lib/i18n';

import {
  SdsProduct,
  SdsSection3,
  SdsSection3Material,
} from '@/interfaces/model/general/sds';
import { NewSdsSection3Material } from '@/lib/constructor/model/general/sds';
import SdsSection3MaterialForm from '@/views/dashboard/sdsDrawer/forms/SdsSection3MaterialForm.vue';
import { VForm } from 'vuetify/lib/components';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  clickDeleteFlag:
    '「削除する」をクリックすると、選択されたデータに削除フラグを付与します。',
  encsNumber: '化審法番号',
  ishlNumber: '安衛法番号',
  concentration: '含有割合・含有量・濃度',
  isStated: 'SDS記載',
  confirmRescueFlag: '削除フラグを取り消しますか',
  clickRescueFlag:
    '「削除フラグを取り消す」をクリックすると、選択されたデータに削除フラグを取り消します。',
  rescueFlag: '削除フラグを取り消す',
  enterData: 'データを入力してください',
  mainSection: '主成分',
});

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
  {
    text: $t(sharedMessages.chemical),
    value: 'materialName',
    sortable: false,
  },
  { text: $t(sharedMessages.casNumber), value: 'casNumber', sortable: false },
  { text: $t(m.encsNumber), value: 'encsNumber', sortable: false },
  { text: $t(m.ishlNumber), value: 'ishlNumber', sortable: false },
  { text: $t(m.concentration), value: 'concentration', sortable: false },
  { text: $t(m.isStated), value: 'is_stated', sortable: false },
  { text: '', value: 'action', sortable: false },
];

const isMaterialConcentrationSecret = ref<boolean>(false);
const isValidUpdateForm = ref<boolean>(false);
const isValidAddForm = ref<boolean>(false);
const form = ref<InstanceType<typeof VForm> | null>(null);
const section3Index = ref<number>(0);
const modalAddSection3Material = ref<boolean>(false);
const modalRescueSection3 = ref<boolean>(false);
const modalDeleteSection3 = ref<boolean>(false);
const modalEditSection3Material = ref<boolean>(false);
const newMaterial = reactive<SdsSection3Material>({
  ...cloneDeep(NewSdsSection3Material),
  sds_id: props.section3.sds_id,
  sds_section3_id: props.section3.id,
  concentration_unit: '%',
});
const updatedMaterial = reactive<SdsSection3Material>({
  ...NewSdsSection3Material,
});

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
  updatedMaterial.concentration_inequality_sign =
    material.concentration_inequality_sign;
  updatedMaterial.concentration_min = material.concentration_min;
  updatedMaterial.concentration_max = material.concentration_max;
  updatedMaterial.concentration_unit = material.concentration_unit;
  updatedMaterial.encs_number = material.encs_number;
  updatedMaterial.ishl_number = material.ishl_number;
  updatedMaterial.is_stated = material.is_stated;
  updatedMaterial.cas_list = material.cas_list;
  updatedMaterial.deleted_at = material.deleted_at;

  isMaterialConcentrationSecret.value =
    material.concentration_min == null && material.concentration_max == null;
};

const concentrationText = (material: SdsSection3Material): string => {
  let text = '';

  switch (material.concentration_inequality_sign) {
    case 0:
      text = $t(sharedMessages.nonenPublic);
      break;
    case 1:
      text =
        material.concentration_min +
        material.concentration_unit +
        $t(sharedMessages.equal);
      break;
    case 2:
      text =
        material.concentration_min +
        material.concentration_unit +
        $t(sharedMessages.greaterThanOrEqual);
      break;
    case 3:
      text =
        material.concentration_min +
        material.concentration_unit +
        $t(sharedMessages.greaterThan);
      break;
    case 4:
      text =
        material.concentration_max +
        material.concentration_unit +
        $t(sharedMessages.lessThanOrEqual);
      break;
    case 5:
      text =
        material.concentration_max +
        material.concentration_unit +
        $t(sharedMessages.lessThan);
      break;
    case 6:
      text =
        material.concentration_min +
        material.concentration_unit +
        $t(sharedMessages.greaterThanOrEqual) +
        material.concentration_max +
        material.concentration_unit +
        $t(sharedMessages.lessThanOrEqual);
      break;
    case 7:
      text =
        material.concentration_min +
        material.concentration_unit +
        $t(sharedMessages.greaterThanOrEqual) +
        material.concentration_max +
        material.concentration_unit +
        $t(sharedMessages.lessThan);
      break;
    case 8:
      text =
        material.concentration_min +
        material.concentration_unit +
        $t(sharedMessages.greaterThan) +
        material.concentration_max +
        material.concentration_unit +
        $t(sharedMessages.lessThanOrEqual);
      break;
    case 9:
      text =
        material.concentration_min +
        material.concentration_unit +
        $t(sharedMessages.greaterThan) +
        material.concentration_max +
        material.concentration_unit +
        $t(sharedMessages.lessThan);
      break;
    default:
      text = $t(sharedMessages.nonenPublic);
      break;
  }

  return text;
};

const clearNewMaterial = (): void => {
  newMaterial.material_name = '';
  newMaterial.concentration = '';
  newMaterial.concentration_inequality_sign = 0;
  newMaterial.concentration_min = 0;
  newMaterial.concentration_max = 0;
  newMaterial.concentration_unit = '%';
  newMaterial.encs_number = '';
  newMaterial.ishl_number = '';
  newMaterial.is_stated = false;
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
  section3.material_list[index].concentration_inequality_sign =
    material.concentration_inequality_sign;
  section3.material_list[index].concentration_min = material.concentration_min;
  section3.material_list[index].concentration_max = material.concentration_max;
  section3.material_list[index].concentration_unit =
    material.concentration_unit;
  section3.material_list[index].encs_number = material.encs_number;
  section3.material_list[index].ishl_number = material.ishl_number;
  section3.material_list[index].cas_list = material.cas_list;
  section3.material_list[index].is_stated = material.is_stated;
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
  data.material_list[section3Index.value].deleted_at = now().toString();
  for (const cas of data.material_list[section3Index.value].cas_list) {
    cas.deleted_at = now().toString();
  }

  emits('update:section3', data);
};

const addMaterial = (): void => {
  const updatedData = structuredClone(props.section3);
  switch (newMaterial.concentration_inequality_sign) {
    case 0:
      newMaterial.concentration_min = null;
      newMaterial.concentration_max = null;
      break;
    case 1:
      newMaterial.concentration_max = newMaterial.concentration_min;
      break;
    case 2:
      newMaterial.concentration_max = 100;
      break;
    case 3:
      newMaterial.concentration_max = 100;
      break;
    case 4:
      newMaterial.concentration_min = 0;
      break;
    case 5:
      newMaterial.concentration_min = 0;
      break;
    case 6:
      break;
    case 7:
      break;
    case 8:
      break;
    case 9:
      break;
    default:
      break;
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
