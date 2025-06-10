<template>
  <div>
    <v-data-table
      :headers="compositionHeader"
      :items="[section3]"
      hide-default-footer
      :no-data-text="$t(sharedMessages.noDataText)"
      data-cy="sds_table_section3_admin_section3_data-table"
      class="pa-5"
    >
      <template #item.composition="{ item }">
        <td
          data-cy="sds_table_section3_admin_section3_data-table__section3-composition"
        >
          <span
            :style="{
              textDecoration: item.deleted_at ? 'line-through' : 'none',
            }"
          >
            {{ CompositionId.fromId(section3.composition_id)[textProperty] }}
          </span>
        </td>
      </template>
      <template #item.action="{ item }">
        <v-btn
          v-if="isEditing"
          :disabled="!isEditing || !!item.deleted_at"
          x-small
          fab
          depressed
          outlined
          color="primary"
          class="mr-2"
          @click="handleEditCompositionButtonClick"
        >
          <v-icon>mdi-pencil</v-icon>
        </v-btn>
      </template>
    </v-data-table>
    <v-dialog v-model="showEditCompositionModal" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>

        <v-divider></v-divider>
        <CompositionForm
          :is-editing="isEditing"
          :is-valid.sync="isValidSection3EditForm"
          :composition-id.sync="updatedCompositionId"
        />
        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditCompositionModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidSection3EditForm"
            color="primary"
            text
            @click="handleUpdateCompositionButtonClick"
          >
            {{ $t(sharedMessages.change) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <!-- Hide Section3 Synonyms for now because of bussiness side matters -->
    <v-data-table
      v-if="false"
      :headers="headerSection3Synonyms"
      :items="[section3]"
      hide-default-footer
      :no-data-text="$t(sharedMessages.noDataText)"
      data-cy="sds_table_section3_admin_section3_data-table"
      class="pa-5"
    >
      <template #item.synonyms="{ item }">
        <td
          data-cy="sds_table_section3_admin_section3_data-table__section3-synonyms"
        >
          <span
            :style="{
              textDecoration: item.deleted_at ? 'line-through' : 'none',
            }"
          >
            {{ item.synonyms.join(',') }}
          </span>
        </td>
      </template>
      <template #item.action="{ item }">
        <v-btn
          v-if="isEditing"
          :disabled="!isEditing || !!item.deleted_at"
          x-small
          fab
          depressed
          outlined
          color="primary"
          class="mr-2"
          @click="handleEditSynonymsButtonClick"
        >
          <v-icon>mdi-pencil</v-icon>
        </v-btn>
      </template>
    </v-data-table>
    <v-dialog v-model="showEditSynonymsModal" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>

        <v-divider></v-divider>
        <SdsSection3MultiInputForm
          :is-editing="isEditing"
          :is-valid.sync="isValidSection3EditForm"
          :label="$t(sharedMessages.synonyms)"
          :data.sync="updatedSynonyms"
        />
        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditSynonymsModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidSection3EditForm"
            color="primary"
            text
            @click="handleUpdateSynonymsButtonClick"
          >
            {{ $t(sharedMessages.change) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <!-- Hide Section3 Aliases for now because of bussiness side matters -->
    <v-data-table
      v-if="false"
      :headers="headerSection3Aliases"
      :items="[section3]"
      hide-default-footer
      :no-data-text="$t(sharedMessages.noDataText)"
      data-cy="sds_table_section3_admin_section3_data-table"
      class="pa-5"
    >
      <template #item.aliases="{ item }">
        <td
          data-cy="sds_table_section3_admin_section3_data-table__section3-aliases"
        >
          <span
            :style="{
              textDecoration: item.deleted_at ? 'line-through' : 'none',
            }"
          >
            {{ item.aliases.join(',') }}
          </span>
        </td>
      </template>
      <template #item.action="{ item }">
        <v-btn
          v-if="isEditing"
          :disabled="!isEditing || !!item.deleted_at"
          x-small
          fab
          depressed
          outlined
          color="primary"
          class="mr-2"
          @click="handleEditAliasesButtonClick"
        >
          <v-icon>mdi-pencil</v-icon>
        </v-btn>
      </template>
    </v-data-table>
    <v-dialog v-model="showEditAliasesModal" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>

        <v-divider></v-divider>
        <SdsSection3MultiInputForm
          :is-editing="isEditing"
          :is-valid.sync="isValidSection3EditForm"
          :label="$t(sharedMessages.aliases)"
          :data.sync="updatedAliases"
        />
        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditAliasesModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidSection3EditForm"
            color="primary"
            text
            @click="handleUpdateAliasesButtonClick"
          >
            {{ $t(sharedMessages.change) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <!-- Hide Section3 ChemicalProperties for now because of bussiness side matters -->
    <v-data-table
      v-if="false"
      :headers="headerSection3ChemicalProperties"
      :items="[section3]"
      hide-default-footer
      :no-data-text="$t(sharedMessages.noDataText)"
      data-cy="sds_table_section3_admin_section3_data-table"
      class="pa-5"
    >
      <template #item.synonyms="{ item }">
        <td
          data-cy="sds_table_section3_admin_section3_data-table__section3-chemical-properties"
        >
          <span
            :style="{
              textDecoration: item.deleted_at ? 'line-through' : 'none',
            }"
          >
            {{ item.chemical_properties.join(',') }}
          </span>
        </td>
      </template>
      <template #item.action="{ item }">
        <v-btn
          v-if="isEditing"
          :disabled="!isEditing || !!item.deleted_at"
          x-small
          fab
          depressed
          outlined
          color="primary"
          class="mr-2"
          @click="handleEditChemicalPropertiesButtonClick"
        >
          <v-icon>mdi-pencil</v-icon>
        </v-btn>
      </template>
    </v-data-table>
    <v-dialog v-model="showEditChemicalPropertiesModal" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>

        <v-divider></v-divider>
        <SdsSection3MultiInputForm
          :is-editing="isEditing"
          :is-valid.sync="isValidSection3EditForm"
          :label="$t(sharedMessages.chemicalProperties)"
          :data.sync="updatedChemicalProperties"
        />
        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditChemicalPropertiesModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidSection3EditForm"
            color="primary"
            text
            @click="handleUpdateChemicalPropertiesButtonClick"
          >
            {{ $t(sharedMessages.change) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue';

import { CompositionId } from '@/lib/enum';
import { SdsProduct, SdsSection3 } from '@/interfaces/model/general/sds';
import SdsSection3MultiInputForm from '@/views/dashboard/sdsDrawer/forms/SdsSection3MultiInputForm.vue';
import CompositionForm from '@/views/dashboard/sdsDrawer/forms/SdsSection3CompositionForm.vue';
import { VForm } from 'vuetify/lib/components';
import { readUserLocale } from '@/store/main/getters';
import { store } from '@/store/index';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';
import { defineMessages } from '@/lib/i18n';

const $t = i18n.t.bind(i18n);
const locale = computed(() => readUserLocale(store));
const textProperty = locale.value === 'ja-JP' ? 'text' : 'textEn';

const m = defineMessages({
  composition: '構成',
});

type Props = {
  isEditing?: boolean;
  section3: SdsSection3;
  productIndex?: number;
  products?: SdsProduct[];
};
const props = withDefaults(defineProps<Props>(), {
  isEditing: false,
  productIndex: 0,
  products: () => [],
});

const compositionHeader = [
  {
    text: $t(m.composition),
    value: 'composition',
    sortable: false,
  },
  { text: '', value: 'action', sortable: false, align: 'end' },
];
const headerSection3Synonyms = [
  { text: $t(sharedMessages.synonyms), value: 'synonyms', sortable: false },
  { text: '', value: 'action', sortable: false, align: 'end' },
];
const headerSection3Aliases = [
  { text: $t(sharedMessages.aliases), value: 'aliases', sortable: false },
  { text: '', value: 'action', sortable: false, align: 'end' },
];
const headerSection3ChemicalProperties = [
  {
    text: $t(sharedMessages.chemicalProperties),
    value: 'chemical_properties',
    sortable: false,
  },
  { text: '', value: 'action', sortable: false, align: 'end' },
];

const isValidSection3EditForm = ref<boolean>(false);
const form = ref<InstanceType<typeof VForm> | null>(null);

const showEditCompositionModal = ref(false);
const showEditSynonymsModal = ref(false);
const showEditAliasesModal = ref(false);
const showEditChemicalPropertiesModal = ref(false);

const updatedCompositionId = ref<number>(0);
const updatedSynonyms = ref<string[]>([]);
const updatedAliases = ref<string[]>([]);
const updatedChemicalProperties = ref<string[]>([]);

const closeEditCompositionModal = (): void => {
  showEditCompositionModal.value = false;
};
const closeEditSynonymsModal = () => {
  showEditSynonymsModal.value = false;
};
const closeEditAliasesModal = () => {
  showEditAliasesModal.value = false;
};
const closeEditChemicalPropertiesModal = () => {
  showEditChemicalPropertiesModal.value = false;
};

const emits = defineEmits<{
  (e: 'update:section3', data: SdsSection3): void;
  (e: 'update:products', data: Array<SdsProduct>): void;
}>();

const handleEditCompositionButtonClick = (): void => {
  showEditCompositionModal.value = true;
  updatedCompositionId.value = props.section3.composition_id;
};

const handleUpdateCompositionButtonClick = () => {
  const section3 = { ...props.section3 };
  section3.composition_id = updatedCompositionId.value;
  emits('update:section3', section3);
  closeEditCompositionModal();
};

const handleEditSynonymsButtonClick = () => {
  showEditSynonymsModal.value = true;
  updatedSynonyms.value =
    props.section3.synonyms.length > 0 ? [...props.section3.synonyms] : [''];
};
const handleUpdateSynonymsButtonClick = () => {
  const section3 = { ...props.section3 };
  section3.synonyms = updatedSynonyms.value.filter((v) => v !== '');
  emits('update:section3', section3);
  closeEditSynonymsModal();
};

const handleEditAliasesButtonClick = () => {
  showEditAliasesModal.value = true;
  updatedAliases.value =
    props.section3.aliases.length > 0 ? [...props.section3.aliases] : [''];
};
const handleUpdateAliasesButtonClick = () => {
  const section3 = { ...props.section3 };
  section3.aliases = updatedAliases.value.filter((v) => v !== '');
  emits('update:section3', section3);
  closeEditAliasesModal();
};

const handleEditChemicalPropertiesButtonClick = () => {
  showEditChemicalPropertiesModal.value = true;
  updatedChemicalProperties.value =
    props.section3.chemical_properties.length > 0
      ? [...props.section3.chemical_properties]
      : [''];
};
const handleUpdateChemicalPropertiesButtonClick = () => {
  const section3 = { ...props.section3 };
  section3.chemical_properties = updatedChemicalProperties.value.filter(
    (v) => v !== ''
  );
  emits('update:section3', section3);
  closeEditChemicalPropertiesModal();
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
