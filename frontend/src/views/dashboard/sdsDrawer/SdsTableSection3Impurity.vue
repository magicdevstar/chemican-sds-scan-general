<template>
  <div>
    <div class="text-subtitle-1 font-weight-bold mb-2 mt-4 pl-5">
      {{ $t(m.impurities) }}
    </div>
    <v-data-table
      :headers="headerSection3"
      :items="section3.impurities_list"
      :items-per-page="section3.impurities_list.length || 1"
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
            openEditSection3ImpurityModal();
            bindUpdatedImpurity(item);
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
              @click="openAddSection3ImpurityModal"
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
          {{ section3.impurities_list[section3Index].material_name }}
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
          {{ section3.impurities_list[section3Index].material_name }}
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
      v-if="isEditing && modalAddSection3Impurity"
      v-model="modalAddSection3Impurity"
      width="1200"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(m.enterData) }}
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection3ImpurityForm
            :is-editing="isEditing"
            :is-valid.sync="isValidAddForm"
            :sds-id="newImpurity.sds_id"
            :sds-section3-id="newImpurity.sds_section3_id"
            :material-name.sync="newImpurity.material_name"
            :cas-list.sync="newImpurity.cas_list"
            :encs-number.sync="newImpurity.encs_number"
            :ishl-number.sync="newImpurity.ishl_number"
            :is-stated.sync="newImpurity.is_stated"
            :concentration.sync="newImpurity.concentration"
            :concentration-min.sync="newImpurity.concentration_min"
            :concentration-max.sync="newImpurity.concentration_max"
            :concentration-inequality-sign.sync="
              newImpurity.concentration_inequality_sign
            "
            :concentration-unit.sync="newImpurity.concentration_unit"
          />
        </template>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeAddSection3ImpurityModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidAddForm"
            color="primary"
            text
            @click="
              addImpurity();
              closeAddSection3ImpurityModal();
              clearNewImpurity();
            "
          >
            {{ $t(sharedMessages.add) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && modalEditSection3Impurity"
      v-model="modalEditSection3Impurity"
      width="1200"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection3ImpurityForm
            :is-editing="isEditing"
            :is-valid.sync="isValidUpdateForm"
            :sds-id="updatedImpurity.sds_id"
            :sds-section3-id="updatedImpurity.sds_section3_id"
            :material-name.sync="updatedImpurity.material_name"
            :cas-list.sync="updatedImpurity.cas_list"
            :encs-number.sync="updatedImpurity.encs_number"
            :ishl-number.sync="updatedImpurity.ishl_number"
            :is-stated.sync="updatedImpurity.is_stated"
            :concentration.sync="updatedImpurity.concentration"
            :concentration-min.sync="updatedImpurity.concentration_min"
            :concentration-max.sync="updatedImpurity.concentration_max"
            :concentration-inequality-sign.sync="
              updatedImpurity.concentration_inequality_sign
            "
            :concentration-unit.sync="updatedImpurity.concentration_unit"
          />
        </template>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditSection3ImpurityModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidUpdateForm"
            color="primary"
            text
            @click="
              updateImpurity(updatedImpurity, section3Index);
              closeEditSection3ImpurityModal();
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
  SdsSection3Impurity,
} from '@/interfaces/model/general/sds';
import { NewSdsSection3Impurity } from '@/lib/constructor/model/general/sds';
import SdsSection3ImpurityForm from '@/views/dashboard/sdsDrawer/forms/SdsSection3ImpurityForm.vue';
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
  impurities: '不純物',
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

const isImpurityConcentrationSecret = ref<boolean>(false);
const isValidUpdateForm = ref<boolean>(false);
const isValidAddForm = ref<boolean>(false);
const form = ref<InstanceType<typeof VForm> | null>(null);
const section3Index = ref<number>(0);
const modalAddSection3Impurity = ref<boolean>(false);
const modalRescueSection3 = ref<boolean>(false);
const modalDeleteSection3 = ref<boolean>(false);
const modalEditSection3Impurity = ref<boolean>(false);
const newImpurity = reactive<SdsSection3Impurity>({
  ...cloneDeep(NewSdsSection3Impurity),
  sds_id: props.section3.sds_id,
  sds_section3_id: props.section3.id,
  concentration_unit: '%',
});
const updatedImpurity = reactive<SdsSection3Impurity>({
  ...NewSdsSection3Impurity,
});

const openAddSection3ImpurityModal = (): void => {
  modalAddSection3Impurity.value = true;
};

const closeAddSection3ImpurityModal = (): void => {
  modalAddSection3Impurity.value = false;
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

const openEditSection3ImpurityModal = (): void => {
  modalEditSection3Impurity.value = true;
};

const closeEditSection3ImpurityModal = (): void => {
  modalEditSection3Impurity.value = false;
};

const emits = defineEmits<{
  (e: 'update:section3', data: SdsSection3): void;
  (e: 'update:products', data: Array<SdsProduct>): void;
}>();

const bindUpdatedImpurity = (impurity: SdsSection3Impurity): void => {
  updatedImpurity.id = impurity.id;
  updatedImpurity.sds_id = impurity.sds_id;
  updatedImpurity.sds_section3_id = impurity.sds_section3_id;
  updatedImpurity.material_name = impurity.material_name;
  updatedImpurity.concentration = impurity.concentration;
  updatedImpurity.concentration_inequality_sign =
    isImpurityConcentrationSecret.value =
      impurity.concentration_min == null && impurity.concentration_max == null;
};

const concentrationText = (impurity: SdsSection3Impurity): string => {
  let text = '';

  switch (impurity.concentration_inequality_sign) {
    case 0:
      text = $t(sharedMessages.nonenPublic);
      break;
    case 1:
      text =
        impurity.concentration_min +
        impurity.concentration_unit +
        $t(sharedMessages.equal);
      break;
    case 2:
      text =
        impurity.concentration_min +
        impurity.concentration_unit +
        $t(sharedMessages.greaterThanOrEqual);
      break;
    case 3:
      text =
        impurity.concentration_min +
        impurity.concentration_unit +
        $t(sharedMessages.greaterThan);
      break;
    case 4:
      text =
        impurity.concentration_max +
        impurity.concentration_unit +
        $t(sharedMessages.lessThanOrEqual);
      break;
    case 5:
      text =
        impurity.concentration_max +
        impurity.concentration_unit +
        $t(sharedMessages.lessThan);
      break;
    case 6:
      text =
        impurity.concentration_min +
        impurity.concentration_unit +
        $t(sharedMessages.greaterThanOrEqual) +
        impurity.concentration_max +
        impurity.concentration_unit +
        $t(sharedMessages.lessThanOrEqual);
      break;
    case 7:
      text =
        impurity.concentration_min +
        impurity.concentration_unit +
        $t(sharedMessages.greaterThanOrEqual) +
        impurity.concentration_max +
        impurity.concentration_unit +
        $t(sharedMessages.lessThan);
      break;
    case 8:
      text =
        impurity.concentration_min +
        impurity.concentration_unit +
        $t(sharedMessages.greaterThan) +
        impurity.concentration_max +
        impurity.concentration_unit +
        $t(sharedMessages.lessThanOrEqual);
      break;
    case 9:
      text =
        impurity.concentration_min +
        impurity.concentration_unit +
        $t(sharedMessages.greaterThan) +
        impurity.concentration_max +
        impurity.concentration_unit +
        $t(sharedMessages.lessThan);
      break;
    default:
      text = $t(sharedMessages.nonenPublic);
      break;
  }

  return text;
};

const clearNewImpurity = (): void => {
  newImpurity.material_name = '';
  newImpurity.concentration = '';
  newImpurity.concentration_inequality_sign = 0;
  newImpurity.concentration_min = 0;
  newImpurity.concentration_max = 0;
  newImpurity.concentration_unit = '%';
  newImpurity.encs_number = '';
  newImpurity.ishl_number = '';
  newImpurity.is_stated = false;
  newImpurity.cas_list = [];
  newImpurity.deleted_at = null;
};

const updateImpurity = (impurity: SdsSection3Impurity, index: number): void => {
  const section3 = { ...props.section3 };
  section3.impurities_list[index].id = impurity.id;
  section3.impurities_list[index].sds_id = impurity.sds_id;
  section3.impurities_list[index].sds_section3_id = impurity.sds_section3_id;
  section3.impurities_list[index].material_name = impurity.material_name;
  section3.impurities_list[index].concentration = impurity.concentration;
  section3.impurities_list[index].concentration_inequality_sign =
    impurity.concentration_inequality_sign;
  section3.impurities_list[index].concentration_min =
    impurity.concentration_min;
  section3.impurities_list[index].concentration_max =
    impurity.concentration_max;
  section3.impurities_list[index].concentration_unit =
    impurity.concentration_unit;
  section3.impurities_list[index].encs_number = impurity.encs_number;
  section3.impurities_list[index].ishl_number = impurity.ishl_number;
  section3.impurities_list[index].cas_list = impurity.cas_list;
  section3.impurities_list[index].is_stated = impurity.is_stated;
  section3.impurities_list[index].deleted_at = impurity.deleted_at;

  emits('update:section3', section3);
};

const rescueSection3 = (): void => {
  const data = props.section3;
  data.impurities_list[section3Index.value].deleted_at = null;
  for (const cas of data.impurities_list[section3Index.value].cas_list) {
    cas.deleted_at = null;
  }

  emits('update:section3', data);
};

const deleteSection3 = (): void => {
  const data = props.section3;
  data.impurities_list[section3Index.value].deleted_at = now().toString();
  for (const cas of data.impurities_list[section3Index.value].cas_list) {
    cas.deleted_at = now().toString();
  }

  emits('update:section3', data);
};

const addImpurity = (): void => {
  const updatedData = structuredClone(props.section3);
  switch (newImpurity.concentration_inequality_sign) {
    case 0:
      newImpurity.concentration_min = null;
      newImpurity.concentration_max = null;
      break;
    case 1:
      newImpurity.concentration_max = newImpurity.concentration_min;
      break;
    case 2:
      newImpurity.concentration_max = 100;
      break;
    case 3:
      newImpurity.concentration_max = 100;
      break;
    case 4:
      newImpurity.concentration_min = 0;
      break;
    case 5:
      newImpurity.concentration_min = 0;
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

  updatedData.impurities_list.push(structuredClone(newImpurity));
  emits('update:section3', updatedData);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
