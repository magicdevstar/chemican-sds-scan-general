<template>
  <div>
    <v-data-table
      :headers="headerSection1"
      :items="importers"
      :items-per-page="importers.length"
      hide-default-footer
      :no-data-text="$t(sharedMessages.noDataText)"
      data-cy="sds_table_section1_admin_section1__importer_data-table"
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
          outlined
          color="primary"
          class="mr-2"
          @click="
            openEditImporterModal();
            bindImporter(index);
            importerIndex = index;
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
            openDeleteImporterModal();
            importerIndex = index;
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
            openRescueImporterModal();
            importerIndex = index;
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
              @click="openAddImporterModal"
            >
              <v-icon> mdi-plus </v-icon
              >{{ $t(sharedMessages.addImporterInfo) }}
            </v-btn>
          </td>
        </tr>
      </template>
    </v-data-table>
    <v-dialog v-if="isEditing" v-model="modalDeleteImporter" width="500">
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
              deleteImporterData();
              closeDeleteImporterModal();
            "
          >
            {{ $t(sharedMessages.delete) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteImporterModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="modalRescueImporter"
      v-model="modalRescueImporter"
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
          <v-btn color="cancel" text @click="closeRescueImporterModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueImporterData();
              closeRescueImporterModal();
            "
          >
            {{ $t(sharedMessages.removeDeleteFlag) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="modalAddImporter" v-model="modalAddImporter" width="1200">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(m.addImporterTitle) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          <SdsSection1ImporterForm
            :is-valid.sync="isValidAddImporter"
            :is-editing="isEditing"
            :name.sync="newImporter.name"
            :address.sync="newImporter.address"
            :department.sync="newImporter.department"
            :phone.sync="newImporter.phone"
            :email.sync="newImporter.email"
          />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeAddImporterModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidAddImporter"
            @click="
              addImporter();
              clearNewSection1Importer();
              closeAddImporterModal();
            "
          >
            {{ $t(sharedMessages.add) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="modalEditImporter" v-model="modalEditImporter" width="1200">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editManufacturerData) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          <SdsSection1ImporterForm
            :is-valid.sync="isValidEditImporter"
            :is-editing="isEditing"
            :name.sync="updatedImporter.name"
            :address.sync="updatedImporter.address"
            :department.sync="updatedImporter.department"
            :phone.sync="updatedImporter.phone"
            :email.sync="updatedImporter.email"
          />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditImporterModal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidEditImporter"
            color="primary"
            text
            @click="
              editImporter();
              closeEditImporterModal();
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
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';

import { NewSdsSection1Importer } from '@/lib/constructor/model/general/sds';
import { SdsSection1Importer } from '@/interfaces/model/general/sds';
import SdsSection1ImporterForm from '@/views/dashboard/sdsDrawer/forms/SdsSection1ImporterForm.vue';
import { VForm } from 'vuetify/lib/components';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  confirmRescue: '第1章輸入者・販売者のデータの削除フラグを外しますか',
  addImporterTitle: '第1章輸入者・販売者のデータを追加してください',
});

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  importers: {
    type: Array as PropType<Array<SdsSection1Importer>>,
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
    text: $t(sharedMessages.contactPhoneNumber),
    value: 'phone',
    sortable: false,
  },
  { text: $t(sharedMessages.email), value: 'email', sortable: false },
  { text: '', value: 'action', sortable: false },
];

const form = ref<InstanceType<typeof VForm> | null>(null);
const importerIndex = ref<number>(0);
const isValidAddImporter = ref<boolean>(false);
const isValidEditImporter = ref<boolean>(false);
const modalAddImporter = ref<boolean>(false);
const modalEditImporter = ref<boolean>(false);
const modalDeleteImporter = ref<boolean>(false);
const modalRescueImporter = ref<boolean>(false);

const newImporter = reactive<SdsSection1Importer>(
  structuredClone(NewSdsSection1Importer)
);
const updatedImporter = reactive<SdsSection1Importer>(
  structuredClone(NewSdsSection1Importer)
);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:importers', data: Array<SdsSection1Importer>): void;
}>();

const bindImporter = (index: number): void => {
  updatedImporter.id = props.importers[index].id;
  updatedImporter.sds_id = props.importers[index].sds_id;
  updatedImporter.sds_product_id = props.importers[index].sds_product_id;
  updatedImporter.name = props.importers[index].name;
  updatedImporter.address = props.importers[index].address;
  updatedImporter.department = props.importers[index].department;
  updatedImporter.phone = props.importers[index].phone;
  updatedImporter.email = props.importers[index].email;
  updatedImporter.created_at = props.importers[index].created_at;
  updatedImporter.updated_at = props.importers[index].updated_at;
  updatedImporter.deleted_at = props.importers[index].deleted_at;
};

const openAddImporterModal = (): void => {
  modalAddImporter.value = true;
};

const openDeleteImporterModal = (): void => {
  modalDeleteImporter.value = true;
};

const openRescueImporterModal = (): void => {
  modalRescueImporter.value = true;
};

const openEditImporterModal = (): void => {
  modalEditImporter.value = true;
};

const closeAddImporterModal = (): void => {
  modalAddImporter.value = false;
};

const closeEditImporterModal = (): void => {
  modalEditImporter.value = false;
};

const closeDeleteImporterModal = (): void => {
  modalDeleteImporter.value = false;
};

const closeRescueImporterModal = (): void => {
  modalRescueImporter.value = false;
};

const addImporter = (): void => {
  const data = structuredClone(props.importers);
  data.push(structuredClone(newImporter));

  emits('update:importers', data);
};

const clearNewSection1Importer = () => {
  newImporter.name = '';
  newImporter.address = '';
  newImporter.department = '';
  newImporter.phone = '';
  newImporter.email = '';
  newImporter.deleted_at = null;
};

const editImporter = () => {
  const data = structuredClone(props.importers);
  data[importerIndex.value].name = updatedImporter.name;
  data[importerIndex.value].address = updatedImporter.address;
  data[importerIndex.value].department = updatedImporter.department;
  data[importerIndex.value].phone = updatedImporter.phone;
  data[importerIndex.value].email = updatedImporter.email;
  data[importerIndex.value].deleted_at = updatedImporter.deleted_at;

  emits('update:importers', data);
};

const deleteImporterData = (): void => {
  const data = structuredClone(props.importers);
  data[importerIndex.value].deleted_at = now().toString();

  emits('update:importers', data);
};

const rescueImporterData = (): void => {
  const data = structuredClone(props.importers);
  data[importerIndex.value].deleted_at = null;

  emits('update:importers', data);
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
