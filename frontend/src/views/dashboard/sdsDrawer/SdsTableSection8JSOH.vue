<template>
  <div>
    <v-data-table
      :headers="headerSection8"
      :items="jsohs"
      :items-per-page="jsohs.length || 1"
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
      <template #item.categoryConcentration="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{
            getSection8JSOHCategoryConcentrationList().find(
              (x) => x.value === item.category_concentration_id
            )?.text
          }}
        </span>
      </template>
      <template #item.categoryDust="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{
            getSection8JSOHCategoryDustList().find(
              (x) => x.value === item.category_dust_id
            )?.text
          }}
        </span>
      </template>
      <template #item.categoryDustRespirable="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{
            getSection8JSOHCategoryDustRespirableList().find(
              (x) => x.value === item.category_dust_respirable_id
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
            openEditJSOHModal();
            section8JSOHIndex = index;
            parseSection8JSOH(item);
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
            openDeleteJSOHModal();
            section8JSOHIndex = index;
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
            section8JSOHIndex = index;
            openRescueJSOHModal();
          "
        >
          <v-icon>mdi-delete-clock-outline</v-icon>
        </v-btn>
      </template>
      <template v-if="isEditing" #foot>
        <tr>
          <td colspan="9">
            <v-btn
              block
              outlined
              color="primary"
              width="100%"
              @click="openAddJSOHModal"
            >
              <v-icon> mdi-plus </v-icon
              >{{ $t(sharedMessages.addExposureLimit) }}
            </v-btn>
          </td>
        </tr>
      </template>
    </v-data-table>
    <v-dialog v-if="isEditing" v-model="modalDeleteJSOH" width="500">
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
              deleteJSOHData();
              closeDeleteJSOHModal();
            "
          >
            {{ $t(sharedMessages.delete) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteJSOHModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>

    <v-dialog v-if="modalRescueJSOH" v-model="modalRescueJSOH" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.removeDeleteFlagTitle) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(sharedMessages.rescueWarning) }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueJSOHModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueJSOHData();
              closeRescueJSOHModal();
            "
          >
            {{ $t(sharedMessages.removeDeleteFlag) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>

    <v-dialog v-if="isEditing" v-model="modalAddJSOH" width="1200">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.enterExposureLimit) }}
        </v-card-title>

        <v-divider></v-divider>
        <SdsSection8JSOHForm
          :is-valid.sync="isValidAddForm"
          :is-editing="isEditing"
          :sds-id="newSection8JSOH.sds_id"
          :sds-section8-j-s-o-h-id="newSection8JSOH.id"
          :category-concentration-id.sync="
            newSection8JSOH.category_concentration_id
          "
          :category-dust-id.sync="newSection8JSOH.category_dust_id"
          :category-dust-respirable-id.sync="
            newSection8JSOH.category_dust_respirable_id
          "
          :concentration.sync="newSection8JSOH.concentration"
          :concentration-unit.sync="newSection8JSOH.concentration_unit"
          :concentration-note.sync="newSection8JSOH.concentration_note"
          :amount.sync="newSection8JSOH.amount"
          :amount-unit.sync="newSection8JSOH.amount_unit"
          :amount-note.sync="newSection8JSOH.amount_note"
          :other.sync="newSection8JSOH.other"
          :products="products"
          :material-list.sync="newSection8JSOH.material_list"
        />
        <v-card-actions>
          <v-btn color="cancel" text @click="closeAddJSOHModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidAddForm"
            @click="
              addJSOH();
              closeAddJSOHModal();
              clearNewJSOH();
            "
          >
            {{ $t(sharedMessages.add) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>

    <v-dialog v-if="isEditing" v-model="modalEditJSOH" width="1200">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection8JSOHForm
            :is-valid.sync="isValidEditForm"
            :is-editing="isEditing"
            :sds-id="updatedSection8JSOH.sds_id"
            :sds-section8-j-s-o-h-id="updatedSection8JSOH.id"
            :category-concentration-id.sync="
              updatedSection8JSOH.category_concentration_id
            "
            :category-dust-id.sync="updatedSection8JSOH.category_dust_id"
            :category-dust-respirable-id.sync="
              updatedSection8JSOH.category_dust_respirable_id
            "
            :concentration.sync="updatedSection8JSOH.concentration"
            :concentration-unit.sync="updatedSection8JSOH.concentration_unit"
            :concentration-note.sync="updatedSection8JSOH.concentration_note"
            :amount.sync="updatedSection8JSOH.amount"
            :amount-unit.sync="updatedSection8JSOH.amount_unit"
            :amount-note.sync="updatedSection8JSOH.amount_note"
            :other.sync="updatedSection8JSOH.other"
            :products="products"
            :material-list.sync="updatedSection8JSOH.material_list"
          />
        </template>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditJSOHModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidEditForm"
            @click="
              closeEditJSOHModal();
              editJSOH();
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
import { SdsProduct, SdsSection8JSOH } from '@/interfaces/model/general/sds';
import { NewSdsSection8JSOH } from '@/lib/constructor/model/general/sds';
import SdsSection8JSOHForm from '@/views/dashboard/sdsDrawer/forms/SdsSection8JSOHForm.vue';
import {
  getSection8JSOHCategoryConcentrationList,
  getSection8JSOHCategoryDustList,
  getSection8JSOHCategoryDustRespirableList,
} from '@/lib/formItem';
import { VForm } from 'vuetify/lib/components';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  categoryDust: '粉塵の区分',
});

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  productIndex: {
    type: Number,
    default: 0,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    required: true,
    default: () => [],
  },
  jsohs: {
    type: Array as PropType<Array<SdsSection8JSOH>>,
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
  {
    text: $t(sharedMessages.category),
    value: 'categoryConcentration',
    sortable: false,
  },
  { text: $t(m.categoryDust), value: 'categoryDust', sortable: false },
  {
    text: $t(sharedMessages.categoryDustRespirable),
    value: 'categoryDustRespirable',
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
const isValidAddForm = ref<InstanceType<typeof VForm> | null>(null);
const isValidEditForm = ref<InstanceType<typeof VForm> | null>(null);
const modalAddJSOH = ref<boolean>(false);
const modalDeleteJSOH = ref<boolean>(false);
const modalEditJSOH = ref<boolean>(false);
const modalRescueJSOH = ref<boolean>(false);

const newSection8JSOH = reactive<SdsSection8JSOH>(
  structuredClone({
    ...NewSdsSection8JSOH,
    concentration_unit: 'ppm',
    amount_unit: 'mg/m³',
  })
);
const updatedSection8JSOH = reactive<SdsSection8JSOH>({
  ...NewSdsSection8JSOH,
});

const materialName = ref<string | FormItem>('');
const cas = ref<Array<string>>([]);

const section8JSOHIndex = ref<number>(0);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:jsoh', data: Array<SdsSection8JSOH>): void;
}>();

const parseConcentration = (section8: SdsSection8JSOH): string => {
  let text = '';
  if (section8.concentration) {
    text += section8.concentration ?? '';
    text += section8.concentration_unit ?? '';
  }

  return text;
};

const parseAmount = (section8: SdsSection8JSOH): string => {
  let text = '';
  if (section8.amount) {
    text += section8.amount ?? '';
    text += section8.amount_unit ?? '';
  }

  return text;
};

const parseSection8JSOH = (item: SdsSection8JSOH): void => {
  if (item.material_list.length) {
    materialName.value = item.material_list[0].material_name;
    if (item.material_list[0].cas_list.length) {
      cas.value = item.material_list[0].cas_list.map((x) => x.cas_number);
    }
  }

  updatedSection8JSOH.category_concentration_id =
    item.category_concentration_id;
  updatedSection8JSOH.category_dust_id = item.category_dust_id;
  updatedSection8JSOH.category_dust_respirable_id =
    item.category_dust_respirable_id;
  updatedSection8JSOH.concentration = item.concentration;
  updatedSection8JSOH.concentration_unit = item.concentration_unit;
  updatedSection8JSOH.concentration_note = item.concentration_note;
  updatedSection8JSOH.amount = item.amount;
  updatedSection8JSOH.amount_unit = item.amount_unit;
  updatedSection8JSOH.amount_note = item.amount_note;
  updatedSection8JSOH.other = item.other;
  updatedSection8JSOH.material_list = item.material_list;
};

const editJSOH = () => {
  const data = structuredClone(props.jsohs);

  data[section8JSOHIndex.value].category_concentration_id =
    updatedSection8JSOH.category_concentration_id;
  data[section8JSOHIndex.value].category_dust_id =
    updatedSection8JSOH.category_dust_id;
  data[section8JSOHIndex.value].category_dust_respirable_id =
    updatedSection8JSOH.category_dust_respirable_id;
  data[section8JSOHIndex.value].concentration =
    updatedSection8JSOH.concentration;
  data[section8JSOHIndex.value].concentration_unit =
    updatedSection8JSOH.concentration_unit;
  data[section8JSOHIndex.value].concentration_note =
    updatedSection8JSOH.concentration_note;
  data[section8JSOHIndex.value].amount = updatedSection8JSOH.amount;
  data[section8JSOHIndex.value].amount_unit = updatedSection8JSOH.amount_unit;
  data[section8JSOHIndex.value].amount_note = updatedSection8JSOH.amount_note;
  data[section8JSOHIndex.value].other = updatedSection8JSOH.other;
  data[section8JSOHIndex.value].material_list =
    updatedSection8JSOH.material_list;

  emits('update:jsoh', data);
};

const deleteJSOHData = (): void => {
  const data = props.jsohs;
  data[section8JSOHIndex.value].deleted_at = now().toString();
  data[section8JSOHIndex.value].material_list.forEach((material) => {
    material.deleted_at = now().toString();
    material.cas_list.forEach((cas) => {
      cas.deleted_at = now().toString();
    });
  });

  emits('update:jsoh', data);
};

const rescueJSOHData = (): void => {
  const data = props.jsohs;
  data[section8JSOHIndex.value].deleted_at = null;
  data[section8JSOHIndex.value].material_list.forEach((material) => {
    material.deleted_at = null;
    material.cas_list.forEach((cas) => {
      cas.deleted_at = null;
    });
  });

  emits('update:jsoh', data);
};

const openAddJSOHModal = (): void => {
  modalAddJSOH.value = true;
};

const closeAddJSOHModal = (): void => {
  modalAddJSOH.value = false;
};

const openDeleteJSOHModal = (): void => {
  modalDeleteJSOH.value = true;
};

const closeDeleteJSOHModal = (): void => {
  modalDeleteJSOH.value = false;
};

const openEditJSOHModal = (): void => {
  modalEditJSOH.value = true;
};

const closeEditJSOHModal = (): void => {
  modalEditJSOH.value = false;
};

const openRescueJSOHModal = (): void => {
  modalRescueJSOH.value = true;
};

const closeRescueJSOHModal = (): void => {
  modalRescueJSOH.value = false;
};

const clearNewJSOH = (): void => {
  newSection8JSOH.category_concentration_id = 0;
  newSection8JSOH.category_dust_id = 0;
  newSection8JSOH.category_dust_respirable_id = 0;
  newSection8JSOH.concentration = null;
  newSection8JSOH.concentration_unit = 'ppm';
  newSection8JSOH.concentration_note = '';
  newSection8JSOH.amount = null;
  newSection8JSOH.amount_unit = 'mg/m³';
  newSection8JSOH.amount_note = '';
  newSection8JSOH.other = '';
  newSection8JSOH.material_list = [];
  newSection8JSOH.deleted_at = null;
};

const addJSOH = (): void => {
  const data: Array<SdsSection8JSOH> = structuredClone(props.jsohs);
  data.push(structuredClone(newSection8JSOH));

  emits('update:jsoh', data);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
