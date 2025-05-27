<template>
  <div>
    <v-data-table
      :headers="headerSection1"
      :items="manufacturers"
      :items-per-page="manufacturers.length"
      hide-default-footer
      :no-data-text="$t(sharedMessages.noDataText)"
      data-cy="sds_table_section1_admin_section1__manufacturer_data-table"
      class="pa-5"
    >
      <template #item.name="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ item.name }}
        </span>
      </template>
      <template #item.address="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ item.address }}
        </span>
      </template>
      <template #item.department="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ item.department }}
        </span>
      </template>
      <template #item.phone="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ item.phone.replaceAll('|', ', ') }}
        </span>
      </template>
      <template #item.email="{ item }">
        <span
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ item.email }}
        </span>
      </template>
      <template v-if="isEditing" #item.action="{ item, index }">
        <v-btn
          v-if="!item.deleted_at"
          :disabled="!isEditing || !!item.deleted_at"
          x-small
          fab
          depressed
          color="primary"
          class="mr-2"
          outlined
          @click="
            openEditManufacturerModal();
            bindManufacturer(index);
            manufacturerIndex = index;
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
            openDeleteManufacturerModal();
            manufacturerIndex = index;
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
            openRescueManufacturerModal();
            manufacturerIndex = index;
          "
        >
          <v-icon>mdi-delete-clock-outline</v-icon>
        </v-btn>
      </template>
      <template #foot>
        <tr>
          <td colspan="5">
            <v-btn
              v-if="isEditing"
              block
              outlined
              color="primary"
              @click="openAddManufacturerModal"
            >
              <v-icon> mdi-plus </v-icon
              >{{ $t(sharedMessages.addManufacturer) }}
            </v-btn>
          </td>
        </tr>
      </template>
    </v-data-table>
    <v-dialog v-if="isEditing" v-model="modalDeleteManufacturer" width="500">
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
              deleteManufacturerData();
              closeDeleteManufacturerModal();
            "
          >
            {{ $t(sharedMessages.delete) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteManufacturerModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="modalRescueManufacturer"
      v-model="modalRescueManufacturer"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(m.confirmRescue) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(sharedMessages.rescueWarning) }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueManufacturerModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueManufacturerData();
              closeRescueManufacturerModal();
            "
          >
            {{ $t(sharedMessages.removeDeleteFlag) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="modalAddManufacturer"
      v-model="modalAddManufacturer"
      width="1200"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editManufacturerData) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          <SdsSection1ManufacturerForm
            :is-valid.sync="isValidAddManufacturer"
            :is-editing="isEditing"
            :name.sync="newManufacturer.name"
            :address.sync="newManufacturer.address"
            :department.sync="newManufacturer.department"
            :phone.sync="newManufacturer.phone"
            :email.sync="newManufacturer.email"
          />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeAddManufacturerModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidAddManufacturer"
            @click="
              addManufacturer();
              clearNewSection1ManufacturerForm();
              closeAddManufacturerModal();
            "
          >
            {{ $t(sharedMessages.add) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="modalEditManufacturer"
      v-model="modalEditManufacturer"
      width="1200"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editManufacturerData) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          <SdsSection1ManufacturerForm
            :is-valid.sync="isValidEditManufacturer"
            :is-editing="isEditing"
            :name.sync="updatedManufacturer.name"
            :address.sync="updatedManufacturer.address"
            :department.sync="updatedManufacturer.department"
            :phone.sync="updatedManufacturer.phone"
            :email.sync="updatedManufacturer.email"
          />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditManufacturerModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              editManufacturer();
              closeEditManufacturerModal();
            "
          >
            {{ $t(sharedMessages.update) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { now } from '@/utils/datetime';
import { reactive, onMounted, PropType, ref, onUpdated } from 'vue';
import { defineMessages } from '@/lib/i18n';

import { NewSdsSection1Manufacturer } from '@/lib/constructor/model/general/sds';
import { SdsSection1Manufacturer } from '@/interfaces/model/general/sds';
import { VForm } from 'vuetify/lib/components';

import SdsSection1ManufacturerForm from '@/views/dashboard/sdsDrawer/forms/SdsSection1ManufacturerForm.vue';

import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  confirmRescue: '第1章製造者のデータの削除フラグを外しますか',
});

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  manufacturers: {
    type: Array as PropType<Array<SdsSection1Manufacturer>>,
    required: true,
    default: () => [],
  },
});

const headerSection1 = [
  { text: $t(sharedMessages.name), value: 'name', sortable: false },
  { text: $t(sharedMessages.address), value: 'address', sortable: false },
  // Hide department column for now because of bussiness side matters
  // {
  //   text: $t(sharedMessages.section1Department),
  //   value: 'department',
  //   sortable: false,
  // },
  {
    text: $t(sharedMessages.phoneNumber),
    value: 'phone',
    sortable: false,
  },
  { text: $t(sharedMessages.email), value: 'email', sortable: false },
  { text: '', value: 'action', sortable: false },
];

const form = ref<InstanceType<typeof VForm> | null>(null);
const manufacturerIndex = ref<number>(0);
const isValidEditManufacturer = ref<boolean>(false);
const isValidAddManufacturer = ref<boolean>(false);
const modalAddManufacturer = ref<boolean>(false);
const modalEditManufacturer = ref<boolean>(false);
const modalDeleteManufacturer = ref<boolean>(false);
const modalRescueManufacturer = ref<boolean>(false);

const updatedManufacturer = reactive<SdsSection1Manufacturer>(
  structuredClone(NewSdsSection1Manufacturer)
);
const newManufacturer = reactive<SdsSection1Manufacturer>(
  structuredClone(NewSdsSection1Manufacturer)
);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:manufacturers', data: Array<SdsSection1Manufacturer>): void;
}>();

const bindManufacturer = (index: number): void => {
  updatedManufacturer.id = props.manufacturers[index].id;
  updatedManufacturer.sds_id = props.manufacturers[index].sds_id;
  updatedManufacturer.sds_product_id =
    props.manufacturers[index].sds_product_id;
  updatedManufacturer.name = props.manufacturers[index].name;
  updatedManufacturer.address = props.manufacturers[index].address;
  updatedManufacturer.department = props.manufacturers[index].department;
  updatedManufacturer.phone = props.manufacturers[index].phone;
  updatedManufacturer.email = props.manufacturers[index].email;
  updatedManufacturer.created_at = props.manufacturers[index].created_at;
  updatedManufacturer.updated_at = props.manufacturers[index].updated_at;
  updatedManufacturer.deleted_at = props.manufacturers[index].deleted_at;
};

const openAddManufacturerModal = (): void => {
  modalAddManufacturer.value = true;
};

const openDeleteManufacturerModal = (): void => {
  modalDeleteManufacturer.value = true;
};

const openRescueManufacturerModal = (): void => {
  modalRescueManufacturer.value = true;
};

const openEditManufacturerModal = (): void => {
  modalEditManufacturer.value = true;
};

const closeAddManufacturerModal = (): void => {
  modalAddManufacturer.value = false;
};

const closeEditManufacturerModal = (): void => {
  modalEditManufacturer.value = false;
};

const closeDeleteManufacturerModal = (): void => {
  modalDeleteManufacturer.value = false;
};

const closeRescueManufacturerModal = (): void => {
  modalRescueManufacturer.value = false;
};

const clearNewSection1ManufacturerForm = () => {
  newManufacturer.name = '';
  newManufacturer.address = '';
  newManufacturer.department = '';
  newManufacturer.phone = '';
  newManufacturer.email = '';
  newManufacturer.deleted_at = null;
};

const editManufacturer = () => {
  const data = structuredClone(props.manufacturers);
  data[manufacturerIndex.value].name = updatedManufacturer.name;
  data[manufacturerIndex.value].address = updatedManufacturer.address;
  data[manufacturerIndex.value].department = updatedManufacturer.department;
  data[manufacturerIndex.value].phone = updatedManufacturer.phone;
  data[manufacturerIndex.value].email = updatedManufacturer.email;
  data[manufacturerIndex.value].deleted_at = updatedManufacturer.deleted_at;

  emits('update:manufacturers', data);
};

const deleteManufacturerData = (): void => {
  const data = structuredClone(props.manufacturers);
  data[manufacturerIndex.value].deleted_at = now().toString();

  emits('update:manufacturers', data);
};

const rescueManufacturerData = (): void => {
  const data = structuredClone(props.manufacturers);
  data[manufacturerIndex.value].deleted_at = null;

  emits('update:manufacturers', data);
};

const addManufacturer = (): void => {
  const data = structuredClone(props.manufacturers);
  data.push(structuredClone(newManufacturer));

  emits('update:manufacturers', data);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});

onUpdated((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
