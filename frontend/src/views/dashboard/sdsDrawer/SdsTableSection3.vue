<template>
  <div>
    <v-data-table
      :headers="headerSection3"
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
          @click="
            openEditSection3Modal();
            bindUpdatedComposition(section3);
          "
        >
          <v-icon>mdi-pencil</v-icon>
        </v-btn>
      </template>
    </v-data-table>
    <v-dialog
      v-if="isEditing && modalEditSection3"
      v-model="modalEditSection3"
      width="800"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection3Form
            :is-editing="isEditing"
            :is-valid.sync="isValidSection3EditForm"
            :composition-id.sync="updatedCompositionId"
          />
        </template>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditSection3Modal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidSection3EditForm"
            color="primary"
            text
            @click="
              updateComposition();
              closeEditSection3Modal();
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
import { PropType, ref, onMounted, computed } from 'vue';

import { CompositionId } from '@/lib/enum';
import { SdsProduct, SdsSection3 } from '@/interfaces/model/general/sds';

import SdsSection3Form from '@/views/dashboard/sdsDrawer/forms/SdsSection3Form.vue';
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
    text: $t(m.composition),
    value: 'composition',
    sortable: false,
  },
  { text: '', value: 'action', sortable: false, align: 'end' },
];

const isValidSection3EditForm = ref<boolean>(false);
const form = ref<InstanceType<typeof VForm> | null>(null);
const modalEditSection3 = ref<boolean>(false);
const updatedCompositionId = ref<number>(0);

const openEditSection3Modal = (): void => {
  modalEditSection3.value = true;
};

const closeEditSection3Modal = (): void => {
  modalEditSection3.value = false;
};

const emits = defineEmits<{
  (e: 'update:section3', data: SdsSection3): void;
  (e: 'update:products', data: Array<SdsProduct>): void;
}>();

const bindUpdatedComposition = (section3: SdsSection3): void => {
  updatedCompositionId.value = section3.composition_id;
};

const updateComposition = (): void => {
  const section3 = { ...props.section3 };
  section3.composition_id = updatedCompositionId.value;

  emits('update:section3', section3);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
