<template>
  <v-form class="sds-table-section1 flex-table-container">
    <v-divider></v-divider>
    <v-expansion-panels v-model="expanded" readonly multiple flat>
      <v-expansion-panel>
        <v-divider></v-divider>
        <v-expansion-panel-content class="pt-3 primary-bg">
          <div class="detail-table" style="overflow-x: auto">
            <v-data-table
              outlined
              :headers="[
                {
                  text: $t(sharedMessages.materialName),
                  value: 'material_name',
                  width: '20%',
                  sortable: false,
                },
                {
                  text: $t(sharedMessages.casNumber),
                  value: 'cas_numbers',
                  width: '20%',
                  sortable: false,
                },
                {
                  text: $t(sharedMessages.law),
                  value: 'law',
                  width: '30%',
                  sortable: false,
                },
                {
                  text: $t(sharedMessages.regulations),
                  value: 'regulations',
                  width: '30%',
                  sortable: false,
                },
                {
                  text: $t(sharedMessages.flag),
                  value: 'flag',
                  width: '10%',
                  sortable: false,
                },

                { text: '', value: 'actions', width: '10%', sortable: false },
              ]"
              :items="section15MaterialRows"
              :items-per-page="section15MaterialRows.length"
              item-key="id"
              class="elevation-1"
              hide-default-footer
              :no-data-text="$t(sharedMessages.noDataText)"
            >
              <template #item.material_name="{ item }">
                <div>
                  {{ item.material_name }}
                </div>
              </template>
              <template #item.cas_numbers="{ item }">
                <div>
                  {{ item.cas_numbers }}
                </div>
              </template>
              <template #item.law="{ item }">
                <div v-if="item.law_id">
                  {{ LawId.fromId(item.law_id)[textProperty] }}
                </div>
              </template>
              <template #item.regulations="{ item }">
                <div v-if="item.regulation1_id">
                  {{ RegulationId.fromId(item.regulation1_id)[textProperty] }}
                </div>
                <div v-if="item.regulation2_id">
                  {{ RegulationId.fromId(item.regulation2_id)[textProperty] }}
                </div>
                <div v-if="item.regulation3_id">
                  {{ RegulationId.fromId(item.regulation3_id)[textProperty] }}
                </div>
                <div v-if="item.regulation4_id">
                  {{ RegulationId.fromId(item.regulation4_id)[textProperty] }}
                </div>
                <div v-if="item.regulation5_id">
                  {{ RegulationId.fromId(item.regulation5_id)[textProperty] }}
                </div>
              </template>
              <template #item.flag="{ item }">
                <v-chip v-if="item.applicable" color="primary" label>
                  {{ $t(sharedMessages.match) }}
                </v-chip>
                <v-chip v-else color="error" label>
                  {{ $t(sharedMessages.noMatch) }}
                </v-chip>
              </template>

              <template #item.actions="{ item, index }">
                <v-btn
                  :disabled="!isEditing || !!item.deleted_at"
                  x-small
                  fab
                  outlined
                  depressed
                  color="primary"
                  class="mr-2"
                  @click="
                    openEditSection15Modal();
                    section15Index = index;
                    parseSection15(item);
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
                    openDeleteSection15Modal();
                    section15Index = index;
                  "
                >
                  <v-icon>mdi-delete</v-icon>
                </v-btn>
                <v-btn
                  v-else
                  :disabled="!isEditing || !item.deleted_at"
                  x-small
                  fab
                  outlined
                  depressed
                  color="primary"
                  @click="
                    section15Index = index;
                    openRescueSection15Modal();
                  "
                >
                  <v-icon>mdi-delete-clock-outline</v-icon>
                </v-btn>
              </template>
            </v-data-table>
          </div>
          <v-btn
            v-if="isEditing"
            style="background-color: #eeeeee"
            block
            outlined
            color="primary"
            @click="
              newSection15.applicable = true;
              openAddSection15Modal();
            "
          >
            <v-icon>mdi-plus</v-icon>{{ $t(sharedMessages.addLaw) }}
          </v-btn>
        </v-expansion-panel-content>
      </v-expansion-panel>
    </v-expansion-panels>

    <!-- Dialogs for editing, deleting, rescuing -->
    <v-dialog
      v-if="isEditing && modalDeleteSection15"
      v-model="modalDeleteSection15"
      width="1200"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{
            $t(sharedMessages.subjectDeleteConfirmation, {
              subject: $t(sharedMessages.chapter15Data),
            })
          }}
        </v-card-title>
        <v-divider></v-divider>
        <v-card-text class="preline">
          {{ $t(sharedMessages.deleteInstruction) }}
        </v-card-text>
        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteSection15Data();
              closeDeleteSection15Modal();
            "
          >
            {{ $t(sharedMessages.delete) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteSection15Modal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && modalRescueSection15"
      v-model="modalRescueSection15"
      width="1200"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.rescueConfirmation) }}
        </v-card-title>
        <v-divider></v-divider>
        <v-card-text>
          {{ $t(sharedMessages.rescueWarning) }}
        </v-card-text>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueSection15Modal()">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueSection15Data();
              closeRescueSection15Modal();
            "
          >
            {{ $t(sharedMessages.removeDeleteFlag) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && modalEditSection15"
      v-model="modalEditSection15"
      width="1200"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>
        <v-divider></v-divider>
        <SdsSection15MaterialForm
          ref="materialUpdateFormRef"
          :section3-material-list="getMaterials"
          :is-valid.sync="isValidUpdateForm"
          :is-editing="isEditing"
          :law-id.sync="updatedSection15.law_id"
          :sds-id="sdsId"
          :regulation1-id.sync="updatedSection15.regulation1_id"
          :regulation2-id.sync="updatedSection15.regulation2_id"
          :regulation3-id.sync="updatedSection15.regulation3_id"
          :regulation4-id.sync="updatedSection15.regulation4_id"
          :regulation5-id.sync="updatedSection15.regulation5_id"
          :material-list.sync="updatedSection15.material_list"
          :applicable.sync="updatedSection15.applicable"
          :selected-material="updatedSection15.material_list[0] || null"
        />
        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="
              closeEditSection15Modal();
              clearNewSection15Form();
            "
          >
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidUpdateForm"
            @click="
              editSection15();
              closeEditSection15Modal();
              clearNewSection15Form();
            "
          >
            {{ $t(sharedMessages.change) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing && modalAddSection15" v-model="modalAddSection15">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.addPrompt) }}
        </v-card-title>
        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection15MaterialForm
            ref="materialNewFormRef"
            :section3-material-list="section3MaterialList"
            :is-valid.sync="isValidAddForm"
            :is-editing="isEditing"
            :law-id.sync="newSection15.law_id"
            :sds-id="sdsId"
            :regulation1-id.sync="newSection15.regulation1_id"
            :regulation2-id.sync="newSection15.regulation2_id"
            :regulation3-id.sync="newSection15.regulation3_id"
            :regulation4-id.sync="newSection15.regulation4_id"
            :regulation5-id.sync="newSection15.regulation5_id"
            :material-list.sync="newSection15.material_list"
            :applicable.sync="newSection15.applicable"
          />
        </template>
        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="
              closeAddSection15Modal();
              clearNewSection15Form();
            "
          >
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidAddForm"
            @click="
              addSection15();
              closeAddSection15Modal();
              clearNewSection15Form();
            "
          >
            {{ $t(sharedMessages.change) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-form>
</template>

<script setup lang="ts">
import { cloneDeep } from 'lodash';
import { now } from '@/utils/datetime';
import { onMounted, onUpdated, PropType, reactive, ref, computed } from 'vue';

import {
  SdsProduct,
  SdsSection15,
  SdsSection15Cas,
  SdsSection15Material,
  SdsSection3Material,
} from '@/interfaces/model/general/sds';
import { NewSdsSection15 } from '@/lib/constructor/model/general/sds';
import { LawId, RegulationId } from '@/lib/enum';
import SdsSection15MaterialForm from '@/views/dashboard/sdsDrawer/forms/SdsSection15MaterialForm.vue';
import { VForm } from 'vuetify/lib/components';

import { readUserLocale } from '@/store/main/getters';
import { store } from '@/store/index';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);
const locale = computed(() => readUserLocale(store));
const textProperty = locale.value === 'ja-JP' ? 'textJp' : 'textEn';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  section15: {
    type: Array as PropType<Array<SdsSection15>>,
    required: true,
    default: () => [],
  },
  productIndex: {
    type: Number,
    default: 0,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    default: () => [],
  },
  section3MaterialList: {
    type: Array as PropType<Array<SdsSection3Material>>,
    default: () => [],
  },
  sdsId: {
    type: Number,
    default: 0,
  },
});

const materialNewFormRef = ref(null);
const materialUpdateFormRef = ref(null);

const getMaterials = computed(() => {
  if (updatedSection15.material_list.length > 0) {
    const material = updatedSection15.material_list[0];
    // Create a new array with filtered section3MaterialList
    const filteredMaterialList = props.section3MaterialList.filter(
      (m) => m.material_name !== material.material_name
    );

    // Return the current material first, then the filtered list
    return [material, ...filteredMaterialList];
  } else {
    return [...props.section3MaterialList];
  }
});

// Flatten section15 so each row is a material from a section15
const section15MaterialRows = computed(() => {
  const rows = [];
  for (const s15 of props.section15) {
    if (Array.isArray(s15.material_list) && s15.material_list.length > 0) {
      for (const mat of s15.material_list) {
        rows.push({
          ...s15,
          material_name: mat.material_name || '',
          material: mat,
          cas_numbers: (mat.cas_list || [])
            .map((cas) => cas.cas_number)
            .join(', '),
        });
      }
    }
  }
  return rows;
});

const isValidUpdateForm = ref<boolean>(false);
const isValidAddForm = ref<boolean>(false);
const form = ref<InstanceType<typeof VForm> | null>(null);
const newSdsSection15Form = ref();
const expanded = ref<Array<number>>([0]);
const modalDeleteSection15 = ref<boolean>(false);
const modalRescueSection15 = ref<boolean>(false);
const modalEditSection15 = ref<boolean>(false);
const modalAddSection15 = ref<boolean>(false);

const newSection15 = reactive({ ...NewSdsSection15 });
const updatedSection15 = reactive({ ...NewSdsSection15 });

const section15Index = ref<number>(0);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:section15', data: Array<SdsSection15>): void;
}>();

const parseSection15 = (section15: SdsSection15): void => {
  updatedSection15.applicable = section15.applicable;
  updatedSection15.law_id = section15.law_id;
  updatedSection15.regulation1_id = section15.regulation1_id;
  updatedSection15.regulation2_id = section15.regulation2_id;
  updatedSection15.regulation3_id = section15.regulation3_id;
  updatedSection15.regulation4_id = section15.regulation4_id;
  updatedSection15.regulation5_id = section15.regulation5_id;
  updatedSection15.text = section15.text;
  updatedSection15.material_list = section15.material_list;
};

const editSection15 = () => {
  if (materialUpdateFormRef.value) {
    materialUpdateFormRef.value.syncMaterials();

    const data = [...cloneDeep(props.section15)];
    data[section15Index.value].applicable = updatedSection15.applicable;
    data[section15Index.value].law_id = updatedSection15.law_id;
    data[section15Index.value].regulation1_id = updatedSection15.regulation1_id;
    data[section15Index.value].regulation2_id = updatedSection15.regulation2_id;
    data[section15Index.value].regulation3_id = updatedSection15.regulation3_id;
    data[section15Index.value].regulation4_id = updatedSection15.regulation4_id;
    data[section15Index.value].regulation5_id = updatedSection15.regulation5_id;
    data[section15Index.value].text = updatedSection15.text;
    data[section15Index.value].material_list = structuredClone(
      updatedSection15.material_list
    );
    emits('update:section15', data);
  }
};

const addSection15 = () => {
  if (materialNewFormRef.value) {
    materialNewFormRef.value.syncMaterials();

    const data: Array<SdsSection15> = [...props.section15];
    data.push({
      ...structuredClone(newSection15),
      sds_id: props.products[props.productIndex].sds_id,
      sds_product_id: props.products[props.productIndex].id,
      law_id: newSection15.law_id,
      regulation1_id: newSection15.regulation1_id,
      regulation2_id: newSection15.regulation2_id,
      regulation3_id: newSection15.regulation3_id,
      regulation4_id: newSection15.regulation4_id,
      regulation5_id: newSection15.regulation5_id,
      text: newSection15.text,
      applicable: newSection15.applicable,
      created_at: now().toString(),
      updated_at: now().toString(),
      deleted_at: null,
      material_list: structuredClone(newSection15.material_list),
    });

    emits('update:section15', data);
  }
};

const clearNewSection15Form = () => {
  newSection15.applicable = false;
  newSection15.law_id = 0;
  newSection15.regulation1_id = 0;
  newSection15.regulation2_id = 0;
  newSection15.regulation3_id = 0;
  newSection15.regulation4_id = 0;
  newSection15.regulation5_id = 0;
  newSection15.text = '';
  newSection15.material_list.splice(0);
  newSection15.deleted_at = null;
};

const deleteSection15Data = (): void => {
  const data = props.section15;
  data[section15Index.value].deleted_at = now().toString();
  data[section15Index.value].material_list.forEach(
    (material: SdsSection15Material) => {
      material.deleted_at = now().toString();
      material.cas_list.forEach((cas: SdsSection15Cas) => {
        cas.deleted_at = now().toString();
      });
    }
  );

  emits('update:section15', data);
};

const rescueSection15Data = (): void => {
  const data = props.section15;
  data[section15Index.value].deleted_at = null;
  data[section15Index.value].material_list.forEach(
    (material: SdsSection15Material) => {
      material.deleted_at = null;
      material.cas_list.forEach((cas: SdsSection15Cas) => {
        cas.deleted_at = null;
      });
    }
  );

  emits('update:section15', data);
};

const openAddSection15Modal = (): void => {
  modalAddSection15.value = true;
};

const closeAddSection15Modal = (): void => {
  modalAddSection15.value = false;
};

const openEditSection15Modal = (): void => {
  modalEditSection15.value = true;
};

const closeEditSection15Modal = (): void => {
  modalEditSection15.value = false;
};

const openDeleteSection15Modal = (): void => {
  modalDeleteSection15.value = true;
};

const closeDeleteSection15Modal = (): void => {
  modalDeleteSection15.value = false;
};

const openRescueSection15Modal = (): void => {
  modalRescueSection15.value = true;
};

const closeRescueSection15Modal = (): void => {
  modalRescueSection15.value = false;
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});

onUpdated((): void => {
  newSdsSection15Form.value;
});
</script>
<style scoped lang="scss">
.preline {
  white-space: pre-line;
}
</style>
