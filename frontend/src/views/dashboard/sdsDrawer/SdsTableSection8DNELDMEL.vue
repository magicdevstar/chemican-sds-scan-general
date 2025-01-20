<template>
  <div>
    <v-data-table
      :headers="headerSection8"
      :items="dnelDmels"
      :items-per-page="dnelDmels.length || 1"
      hide-default-footer
      :no-data-text="$t(sharedMessages.noDataText)"
      data-cy="sds_table_section3_admin_section3_data-table"
    >
      <template #item.materialName="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{
            item.material_list
              .filter((x) => !x.deleted_at)
              .map((x) => x.material_name)
              .join(', ')
          }}
        </span>
      </template>
      <template #item.casNumber="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{
            item.material_list
              .filter((x) => !x.deleted_at)
              .map((x) =>
                x.cas_list
                  .filter((y) => !y.deleted_at)
                  .map((cas) => cas.cas_number)
                  .join(', ')
              )
              .join(', ')
          }}
        </span>
      </template>
      <template #item.categoryUser="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{
            getSection8DNELDMELCateoryUserList().find(
              (x) => x.value === item.category_user_id
            )?.text
          }}
        </span>
      </template>
      <template #item.categoryTerm="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{
            getSection8DNELDMELCateoryTermList().find(
              (x) => x.value === item.category_term_id
            )?.text
          }}
        </span>
      </template>
      <template #item.categoryDustRoute="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{
            getSection8DNELDMELCateoryDustRouteList().find(
              (x) => x.value === item.category_dust_route_id
            )?.text
          }}
        </span>
      </template>
      <template #item.categoryMeasurement="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{
            getSection8DNELDMELCateoryMeasurementList().find(
              (x) => x.value === item.category_measurement_id
            )?.text
          }}
        </span>
      </template>
      <template #item.concentration="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ parseConcentration(item) }}
        </span>
      </template>
      <template #item.amount="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ parseAmount(item) }}
        </span>
      </template>
      <template #item.other="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ item.other }}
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
            openEditDNELDMELModal();
            section8DNELDMELIndex = index;
            parseSection8DNELDMEL(item);
          "
        >
          <v-icon>mdi-pencil</v-icon>
        </v-btn>
        <v-btn
          v-if="!item.deleted_at"
          :disabled="!isEditing || !!item.deleted_at"
          x-small
          fab
          depressed
          outlined
          color="error"
          @click="
            openDeleteDNELDMELModal();
            section8DNELDMELIndex = index;
          "
        >
          <v-icon>mdi-delete</v-icon>
        </v-btn>
        <v-btn
          v-else
          :disabled="!isEditing || !item.deleted_at"
          x-small
          fab
          depressed
          outlined
          color="primary"
          @click="
            section8DNELDMELIndex = index;
            openRescueDNELDMELModal();
          "
        >
          <v-icon>mdi-delete-clock-outline</v-icon>
        </v-btn>
      </template>
      <template v-if="isEditing" #foot>
        <tr>
          <td colspan="10">
            <v-btn
              block
              outlined
              color="primary"
              width="100%"
              @click="openAddDNELDMELModal"
            >
              <v-icon> mdi-plus </v-icon
              >{{ $t(sharedMessages.addExposureLimit) }}
            </v-btn>
          </td>
        </tr>
      </template>
    </v-data-table>
    <v-dialog v-if="isEditing" v-model="modalDeleteDNELDMEL" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.confirmDelete) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(sharedMessages.deleteWarning) }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteDNELDMELData();
              closeDeleteDNELDMELModal();
            "
          >
            {{ $t(sharedMessages.delete) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteDNELDMELModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="modalRescueDNELDMEL"
      v-model="modalRescueDNELDMEL"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.removeDeleteFlag) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(sharedMessages.rescueWarning) }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueDNELDMELModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueDNELDMELData();
              closeRescueDNELDMELModal();
            "
          >
            {{ $t(sharedMessages.removeDeleteFlag) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalAddDNELDMEL" width="1200">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.enterExposureLimit) }}
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection8DNELDMELForm
            :is-valid.sync="isValidAddForm"
            :is-editing="isEditing"
            :sds-id="newSection8DNELDMEL.sds_id"
            :sds-section8-d-n-e-l-d-m-e-l-id="newSection8DNELDMEL.id"
            :category-user-id.sync="newSection8DNELDMEL.category_user_id"
            :category-term-id.sync="newSection8DNELDMEL.category_term_id"
            :category-measurement-id.sync="
              newSection8DNELDMEL.category_measurement_id
            "
            :category-dust-route-id.sync="
              newSection8DNELDMEL.category_dust_route_id
            "
            :concentration.sync="newSection8DNELDMEL.concentration"
            :concentration-unit.sync="newSection8DNELDMEL.concentration_unit"
            :concentration-note.sync="newSection8DNELDMEL.concentration_note"
            :amount.sync="newSection8DNELDMEL.amount"
            :amount-unit.sync="newSection8DNELDMEL.amount_unit"
            :amount-note.sync="newSection8DNELDMEL.amount_note"
            :other.sync="newSection8DNELDMEL.other"
            :products="products"
            :material-list.sync="newSection8DNELDMEL.material_list"
          />
        </template>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeAddDNELDMELModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidAddForm"
            @click="
              addDNELDMEL();
              clearNewDNELDMEL();
              closeAddDNELDMELModal();
            "
          >
            {{ $t(sharedMessages.add) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditDNELDMEL" width="1200">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection8DNELDMELForm
            :is-valid.sync="isValidEditForm"
            :is-editing="isEditing"
            :sds-id="updatedSection8DNELDMEL.sds_id"
            :sds-section8-d-n-e-l-d-m-e-l-id="updatedSection8DNELDMEL.id"
            :category-user-id.sync="updatedSection8DNELDMEL.category_user_id"
            :category-term-id.sync="updatedSection8DNELDMEL.category_term_id"
            :category-measurement-id.sync="
              updatedSection8DNELDMEL.category_measurement_id
            "
            :category-dust-route-id.sync="
              updatedSection8DNELDMEL.category_dust_route_id
            "
            :concentration.sync="updatedSection8DNELDMEL.concentration"
            :concentration-unit.sync="
              updatedSection8DNELDMEL.concentration_unit
            "
            :concentration-note.sync="
              updatedSection8DNELDMEL.concentration_note
            "
            :amount.sync="updatedSection8DNELDMEL.amount"
            :amount-unit.sync="updatedSection8DNELDMEL.amount_unit"
            :amount-note.sync="updatedSection8DNELDMEL.amount_note"
            :other.sync="updatedSection8DNELDMEL.other"
            :products="products"
            :material-list.sync="updatedSection8DNELDMEL.material_list"
          />
        </template>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditDNELDMELModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidEditForm"
            @click="
              editDNELDMEL();
              closeEditDNELDMELModal();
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
import { now } from '@/utils/datetime';
import { onMounted, PropType, ref, reactive } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import {
  SdsProduct,
  SdsSection8DNELDMEL,
} from '@/interfaces/model/general/sds';
import { NewSdsSection8DNELDMEL } from '@/lib/constructor/model/general/sds';

import SdsSection8DNELDMELForm from '@/views/dashboard/sdsDrawer/forms/SdsSection8DNELDMELForm.vue';
import {
  getSection8DNELDMELCateoryDustRouteList,
  getSection8DNELDMELCateoryMeasurementList,
  getSection8DNELDMELCateoryTermList,
  getSection8DNELDMELCateoryUserList,
} from '@/lib/formItem';
import { VForm } from 'vuetify/lib/components';

import sharedMessages from '@/lib/shared-messages';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  categoryUser: '対象者',
  categoryTerm: '期間',
  categoryDustRoute: '経路',
  categoryMeasurement: '計測区分',
});

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    required: true,
    default: () => [],
  },
  dnelDmels: {
    type: Array as PropType<Array<SdsSection8DNELDMEL>>,
    required: true,
    default: () => [],
  },
});

const headerSection8 = [
  {
    text: $t(sharedMessages.materialName),
    value: 'materialName',
    sortable: false,
  },
  { text: $t(sharedMessages.casNumber), value: 'casNumber', sortable: false },
  { text: $t(m.categoryUser), value: 'categoryUser', sortable: false },
  { text: $t(m.categoryTerm), value: 'categoryTerm', sortable: false },
  {
    text: $t(m.categoryDustRoute),
    value: 'categoryDustRoute',
    sortable: false,
  },
  {
    text: $t(m.categoryMeasurement),
    value: 'categoryMeasurement',
    sortable: false,
  },
  {
    text: $t(sharedMessages.ppm),
    value: 'concentration',
    sortable: false,
  },
  { text: $t(sharedMessages.mgPerM3), value: 'amount', sortable: false },
  { text: $t(sharedMessages.other), value: 'other', sortable: false },
  { text: '', value: 'action', sortable: false },
];

const form = ref<InstanceType<typeof VForm> | null>(null);
const modalAddDNELDMEL = ref<boolean>(false);
const modalDeleteDNELDMEL = ref<boolean>(false);
const modalEditDNELDMEL = ref<boolean>(false);
const modalRescueDNELDMEL = ref<boolean>(false);
const isValidEditForm = ref<boolean>(false);
const isValidAddForm = ref<boolean>(false);

const newSection8DNELDMEL = reactive<SdsSection8DNELDMEL>(
  structuredClone({
    ...NewSdsSection8DNELDMEL,
    concentration_unit: 'ppm',
    amount_unit: 'mg/m³',
  })
);
const updatedSection8DNELDMEL = reactive<SdsSection8DNELDMEL>(
  structuredClone(NewSdsSection8DNELDMEL)
);
const materialName = ref<string | FormItem>('');
const cas = ref<Array<string>>([]);

const section8DNELDMELIndex = ref<number>(0);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:dnelDmel', data: Array<SdsSection8DNELDMEL>): void;
}>();

const parseConcentration = (section8: SdsSection8DNELDMEL): string => {
  let text = '';
  if (section8.concentration) {
    text += section8.concentration ?? '';
    text += section8.concentration_unit ?? '';
  }
  return text;
};

const parseAmount = (section8: SdsSection8DNELDMEL): string => {
  let text = '';
  if (section8.amount) {
    text += section8.amount ?? '';
    text += section8.amount_unit ?? '';
  }
  return text;
};

const parseSection8DNELDMEL = (item: SdsSection8DNELDMEL): void => {
  if (item.material_list.length) {
    materialName.value = item.material_list[0].material_name;
    if (item.material_list[0].cas_list.length) {
      cas.value = item.material_list[0].cas_list.map((x) => x.cas_number);
    }
  }

  updatedSection8DNELDMEL.category_user_id = item.category_user_id;
  updatedSection8DNELDMEL.category_term_id = item.category_term_id;
  updatedSection8DNELDMEL.category_dust_route_id = item.category_dust_route_id;
  updatedSection8DNELDMEL.category_measurement_id =
    item.category_measurement_id;
  updatedSection8DNELDMEL.concentration = item.concentration;
  updatedSection8DNELDMEL.concentration_unit = item.concentration_unit;
  updatedSection8DNELDMEL.concentration_note = item.concentration_note;
  updatedSection8DNELDMEL.amount = item.amount;
  updatedSection8DNELDMEL.amount_unit = item.amount_unit;
  updatedSection8DNELDMEL.amount_note = item.amount_note;
  updatedSection8DNELDMEL.other = item.other;
  updatedSection8DNELDMEL.material_list = item.material_list;
};

const editDNELDMEL = () => {
  const data = structuredClone(props.dnelDmels);

  data[section8DNELDMELIndex.value].category_user_id =
    updatedSection8DNELDMEL.category_user_id;
  data[section8DNELDMELIndex.value].category_term_id =
    updatedSection8DNELDMEL.category_term_id;
  data[section8DNELDMELIndex.value].category_dust_route_id =
    updatedSection8DNELDMEL.category_dust_route_id;
  data[section8DNELDMELIndex.value].category_measurement_id =
    updatedSection8DNELDMEL.category_measurement_id;
  data[section8DNELDMELIndex.value].concentration =
    updatedSection8DNELDMEL.concentration;
  data[section8DNELDMELIndex.value].concentration_unit =
    updatedSection8DNELDMEL.concentration_unit;
  data[section8DNELDMELIndex.value].concentration_note =
    updatedSection8DNELDMEL.concentration_note;
  data[section8DNELDMELIndex.value].amount = updatedSection8DNELDMEL.amount;
  data[section8DNELDMELIndex.value].amount_unit =
    updatedSection8DNELDMEL.amount_unit;
  data[section8DNELDMELIndex.value].amount_note =
    updatedSection8DNELDMEL.amount_note;
  data[section8DNELDMELIndex.value].other = updatedSection8DNELDMEL.other;
  data[section8DNELDMELIndex.value].material_list =
    updatedSection8DNELDMEL.material_list;

  emits('update:dnelDmel', data);
};

const deleteDNELDMELData = (): void => {
  const data = props.dnelDmels;
  data[section8DNELDMELIndex.value].deleted_at = now().toString();
  data[section8DNELDMELIndex.value].material_list.forEach((material) => {
    material.deleted_at = now().toString();
    material.cas_list.forEach((cas) => {
      cas.deleted_at = now().toString();
    });
  });

  emits('update:dnelDmel', data);
};

const rescueDNELDMELData = (): void => {
  const data = props.dnelDmels;
  data[section8DNELDMELIndex.value].deleted_at = null;
  data[section8DNELDMELIndex.value].material_list.forEach((material) => {
    material.deleted_at = null;
    material.cas_list.forEach((cas) => {
      cas.deleted_at = null;
    });
  });

  emits('update:dnelDmel', data);
};

const openAddDNELDMELModal = (): void => {
  modalAddDNELDMEL.value = true;
};

const closeAddDNELDMELModal = (): void => {
  modalAddDNELDMEL.value = false;
};

const openDeleteDNELDMELModal = (): void => {
  modalDeleteDNELDMEL.value = true;
};

const closeDeleteDNELDMELModal = (): void => {
  modalDeleteDNELDMEL.value = false;
};

const openEditDNELDMELModal = (): void => {
  modalEditDNELDMEL.value = true;
};

const closeEditDNELDMELModal = (): void => {
  modalEditDNELDMEL.value = false;
};

const openRescueDNELDMELModal = (): void => {
  modalRescueDNELDMEL.value = true;
};

const closeRescueDNELDMELModal = (): void => {
  modalRescueDNELDMEL.value = false;
};

const clearNewDNELDMEL = (): void => {
  newSection8DNELDMEL.category_user_id = 0;
  newSection8DNELDMEL.category_term_id = 0;
  newSection8DNELDMEL.category_dust_route_id = 0;
  newSection8DNELDMEL.category_measurement_id = 0;
  newSection8DNELDMEL.concentration = null;
  newSection8DNELDMEL.concentration_unit = 'ppm';
  newSection8DNELDMEL.concentration_note = '';
  newSection8DNELDMEL.amount = null;
  newSection8DNELDMEL.amount_unit = 'mg/m³';
  newSection8DNELDMEL.amount_note = '';
  newSection8DNELDMEL.other = '';
  newSection8DNELDMEL.material_list = [];
  newSection8DNELDMEL.deleted_at = null;
};

const addDNELDMEL = (): void => {
  const data: Array<SdsSection8DNELDMEL> = structuredClone(props.dnelDmels);
  data.push(structuredClone(newSection8DNELDMEL));

  emits('update:dnelDmel', data);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
