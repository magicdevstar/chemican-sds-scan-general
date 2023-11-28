<template>
  <div>
    <v-data-table
      :headers="headerSection3"
      :items="[section3]"
      hide-default-footer
      no-data-text="データが登録されていません"
      data-cy="sds_table_section3_admin_section3_data-table"
      class="pa-5"
    >
      <template v-slot:item.composition="{ item, index }">
        <td
          data-cy="sds_table_section3_admin_section3_data-table__section3-composition"
        >
          <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
            {{ CompositionId.fromId(section3.composition_id).text }}
          </span>
        </td>
      </template>
      <template v-slot:item.action="{ item, index }">
        <v-btn
          v-if="isEditing"
          @click="
            openEditSection3Modal();
            bindUpdatedComposition(section3);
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
      </template>
    </v-data-table>
    <v-dialog v-if="isEditing && modalEditSection3" v-model="modalEditSection3" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          編集を行なってください
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection3Form
            :isEditing="isEditing"
            :isValid.sync="isValidSection3EditForm"
            :compositionId.sync="updatedCompositionId"
          />
        </template>
        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="closeEditSection3Modal"
          >
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidSection3EditForm"
            @click="
              updateComposition();
              closeEditSection3Modal();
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
import { PropType, ref, onMounted } from 'vue';

import { CompositionId } from '@/lib/enum';
import {
  SdsProduct,
  SdsSection3,
} from '@/interfaces/model/general/sds';

import SdsSection3Form from '@/views/components/views/sds/SdsSection3Form.vue';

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
  { text: '構成', value: 'composition', sortable: false },
  { text: '', value: 'action', sortable: false, align: 'end' },
];

const isValidSection3EditForm = ref<boolean>(false);
const form = ref<any | null>(null);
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
