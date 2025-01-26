<template>
  <div>
    <v-data-table
      :headers="headerSection8"
      :items="acgihs"
      :items-per-page="acgihs.length || 1"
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
      <template #item.category="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{
            getSection8ACGIHCateoryList().find(
              (x) => x.value === item.category_id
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
            openEditACGIHModal();
            section8ACGIHIndex = index;
            parseSection8ACGIH(item);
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
            openDeleteACGIHModal();
            section8ACGIHIndex = index;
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
            section8ACGIHIndex = index;
            openRescueACGIHModal();
          "
        >
          <v-icon>mdi-delete-clock-outline</v-icon>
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
              @click="openAddACGIHModal"
            >
              <v-icon> mdi-plus </v-icon
              >{{ $t(sharedMessages.addExposureLimit) }}
            </v-btn>
          </td>
        </tr>
      </template>
    </v-data-table>
    <v-dialog v-if="isEditing" v-model="modalDeleteACGIH" width="500">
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
              deleteACGIHData();
              closeDeleteACGIHModal();
            "
          >
            {{ $t(sharedMessages.delete) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteACGIHModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="modalRescueACGIH" v-model="modalRescueACGIH" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.removeDeleteFlagTitle) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(sharedMessages.rescueWarning) }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueACGIHModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueACGIHData();
              closeRescueACGIHModal();
            "
          >
            {{ $t(sharedMessages.removeDeleteFlag) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalAddACGIH" width="1200">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(m.addDataTitle) }}
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection8ACGIHForm
            :is-valid.sync="isValidAddForm"
            :is-editing="isEditing"
            :sds-id="newSection8ACGIH.sds_id"
            :sds-section8-a-c-g-i-h-id="newSection8ACGIH.id"
            :category-id.sync="newSection8ACGIH.category_id"
            :concentration.sync="newSection8ACGIH.concentration"
            :concentration-unit.sync="newSection8ACGIH.concentration_unit"
            :concentration-note.sync="newSection8ACGIH.concentration_note"
            :amount.sync="newSection8ACGIH.amount"
            :amount-unit.sync="newSection8ACGIH.amount_unit"
            :amount-note.sync="newSection8ACGIH.amount_note"
            :other.sync="newSection8ACGIH.other"
            :products="products"
            :material-list.sync="newSection8ACGIH.material_list"
          />
        </template>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeAddACGIHModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            text
            :disabled="!isValidAddForm"
            color="primary"
            @click="
              addNewACGIH();
              clearNewACGIH();
              closeAddACGIHModal();
            "
          >
            {{ $t(sharedMessages.add) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditACGIH" width="1200">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection8ACGIHForm
            :is-valid.sync="isValidEditForm"
            :is-editing="isEditing"
            :sds-id="updatedSection8ACGIH.sds_id"
            :sds-section8-a-c-g-i-h-id="updatedSection8ACGIH.id"
            :category-id.sync="updatedSection8ACGIH.category_id"
            :concentration.sync="updatedSection8ACGIH.concentration"
            :concentration-unit.sync="updatedSection8ACGIH.concentration_unit"
            :concentration-note.sync="updatedSection8ACGIH.concentration_note"
            :amount.sync="updatedSection8ACGIH.amount"
            :amount-unit.sync="updatedSection8ACGIH.amount_unit"
            :amount-note.sync="updatedSection8ACGIH.amount_note"
            :other.sync="updatedSection8ACGIH.other"
            :products="products"
            :material-list.sync="updatedSection8ACGIH.material_list"
          />
        </template>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditACGIHModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            text
            :disabled="!isValidEditForm"
            color="primary"
            @click="
              closeEditACGIHModal();
              editACGIH();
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
import { SdsProduct, SdsSection8ACGIH } from '@/interfaces/model/general/sds';
import { NewSdsSection8ACGIH } from '@/lib/constructor/model/general/sds';

import SdsSection8ACGIHForm from '@/views/dashboard/sdsDrawer/forms/SdsSection8ACGIHForm.vue';
import { getSection8ACGIHCateoryList } from '@/lib/formItem';
import { VForm } from 'vuetify/lib/components';

import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  addDataTitle: '暴露限界値に追加するデータを入力してください',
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
  acgihs: {
    type: Array as PropType<Array<SdsSection8ACGIH>>,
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
  { text: $t(sharedMessages.category), value: 'category', sortable: false },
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
const modalAddACGIH = ref<boolean>(false);
const modalDeleteACGIH = ref<boolean>(false);
const modalEditACGIH = ref<boolean>(false);
const modalRescueACGIH = ref<boolean>(false);
const isValidAddForm = ref<boolean>(false);
const isValidEditForm = ref<boolean>(false);

const newSection8ACGIH = reactive<SdsSection8ACGIH>(
  structuredClone({
    ...NewSdsSection8ACGIH,
    concentration_unit: 'ppm',
    amount_unit: 'mg/m³',
  })
);
const updatedSection8ACGIH = reactive<SdsSection8ACGIH>({
  ...NewSdsSection8ACGIH,
});

const materialName = ref<string | FormItem>('');
const cas = ref<Array<string>>([]);

const section8ACGIHIndex = ref<number>(0);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:acgih', data: Array<SdsSection8ACGIH>): void;
}>();

const parseConcentration = (section8: SdsSection8ACGIH): string => {
  let text = '';
  if (section8.concentration) {
    text += section8.concentration ?? '';
    text += section8.concentration_unit ?? '';
  }
  return text;
};

const parseAmount = (section8: SdsSection8ACGIH): string => {
  let text = '';
  if (section8.amount) {
    text += section8.amount ?? '';
    text += section8.amount_unit ?? '';
  }
  return text;
};

const parseSection8ACGIH = (item: SdsSection8ACGIH): void => {
  if (item.material_list.length) {
    materialName.value = item.material_list[0].material_name;
    if (item.material_list[0].cas_list.length) {
      cas.value = item.material_list[0].cas_list.map((x) => x.cas_number);
    }
  }

  updatedSection8ACGIH.category_id = item.category_id;
  updatedSection8ACGIH.concentration = item.concentration;
  updatedSection8ACGIH.concentration_unit = item.concentration_unit;
  updatedSection8ACGIH.concentration_note = item.concentration_note;
  updatedSection8ACGIH.amount = item.amount;
  updatedSection8ACGIH.amount_unit = item.amount_unit;
  updatedSection8ACGIH.amount_note = item.amount_note;
  updatedSection8ACGIH.other = item.other;
  updatedSection8ACGIH.material_list = item.material_list;
};

const editACGIH = () => {
  const data = structuredClone(props.acgihs);

  data[section8ACGIHIndex.value].category_id = updatedSection8ACGIH.category_id;
  data[section8ACGIHIndex.value].concentration =
    updatedSection8ACGIH.concentration;
  data[section8ACGIHIndex.value].concentration_unit =
    updatedSection8ACGIH.concentration_unit;
  data[section8ACGIHIndex.value].concentration_note =
    updatedSection8ACGIH.concentration_note;
  data[section8ACGIHIndex.value].amount = updatedSection8ACGIH.amount;
  data[section8ACGIHIndex.value].amount_unit = updatedSection8ACGIH.amount_unit;
  data[section8ACGIHIndex.value].amount_note = updatedSection8ACGIH.amount_note;
  data[section8ACGIHIndex.value].other = updatedSection8ACGIH.other;
  data[section8ACGIHIndex.value].material_list =
    updatedSection8ACGIH.material_list;

  emits('update:acgih', data);
};

const deleteACGIHData = (): void => {
  const data = props.acgihs;
  data[section8ACGIHIndex.value].deleted_at = now().toString();
  data[section8ACGIHIndex.value].material_list.forEach((material) => {
    material.deleted_at = now().toString();
    material.cas_list.forEach((cas) => {
      cas.deleted_at = now().toString();
    });
  });

  emits('update:acgih', data);
};

const rescueACGIHData = (): void => {
  const data = props.acgihs;
  data[section8ACGIHIndex.value].deleted_at = null;
  data[section8ACGIHIndex.value].material_list.forEach((material) => {
    material.deleted_at = null;
    material.cas_list.forEach((cas) => {
      cas.deleted_at = null;
    });
  });

  emits('update:acgih', data);
};

const openAddACGIHModal = (): void => {
  modalAddACGIH.value = true;
};

const openDeleteACGIHModal = (): void => {
  modalDeleteACGIH.value = true;
};

const closeDeleteACGIHModal = (): void => {
  modalDeleteACGIH.value = false;
};

const openEditACGIHModal = (): void => {
  modalEditACGIH.value = true;
};

const closeAddACGIHModal = (): void => {
  modalAddACGIH.value = false;
};

const closeEditACGIHModal = (): void => {
  modalEditACGIH.value = false;
};

const openRescueACGIHModal = (): void => {
  modalRescueACGIH.value = true;
};

const closeRescueACGIHModal = (): void => {
  modalRescueACGIH.value = false;
};

const clearNewACGIH = (): void => {
  newSection8ACGIH.category_id = 0;
  newSection8ACGIH.concentration = null;
  newSection8ACGIH.concentration_unit = 'ppm';
  newSection8ACGIH.concentration_note = '';
  newSection8ACGIH.amount = null;
  newSection8ACGIH.amount_unit = 'mg/m³';
  newSection8ACGIH.amount_note = '';
  newSection8ACGIH.other = '';
  newSection8ACGIH.material_list = [];
  newSection8ACGIH.deleted_at = null;
};

const addNewACGIH = (): void => {
  const data: Array<SdsSection8ACGIH> = structuredClone(props.acgihs);
  data.push(structuredClone(newSection8ACGIH));

  emits('update:acgih', data);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
