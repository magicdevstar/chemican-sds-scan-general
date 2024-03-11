<template>
  <v-form class="sds-table-section1 flex-table-container">
    <template>
      <v-expansion-panels readonly multiple flat v-model="expanded">
        <v-expansion-panel>
          <v-expansion-panel-header>
            <span class="font-weight-bold"
              >{{ products[productIndex]?.name }}が該当する法令</span
            ></v-expansion-panel-header
          >
          <v-divider></v-divider>
          <v-expansion-panel-content class="pt-3 primary-bg">
            <div class="detail-table">
              <v-data-table
                :headers="headerSection15Applicable"
                :items="section15"
                hide-default-footer
                :items-per-page="section15.length"
                no-data-text="データが登録されていません"
                data-cy="sds_table_section3_admin_section3_data-table"
              >
                <template v-slot:item="{ item, index }">
                  <tr v-show="item.applicable">
                    <td>
                      <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
                        {{
                          item.material_list.filter((x) => !x.deleted_at)
                            .map((x) => x.material_name)
                            .join(', ')
                        }}
                      </span>
                    </td>
                    <td>
                      <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
                        {{
                          item.material_list.filter((x) => !x.deleted_at)
                            .map((x) =>
                              x.cas_list.filter((y) => !y.deleted_at)
                                .map((cas) => cas.cas_number)
                                .join(', ')
                            )
                            .join(', ')
                        }}
                      </span>
                    </td>
                    <td>
                      <div v-if="item.law_id">
                        {{ LawId.fromId(item.law_id).textJp }}
                      </div>
                      <div v-if="item.regulation1_id">
                        {{ RegulationId.fromId(item.regulation1_id).textJp }}
                      </div>
                      <div v-if="item.regulation2_id">
                        {{ RegulationId.fromId(item.regulation2_id).textJp }}
                      </div>
                      <div v-if="item.regulation3_id">
                        {{ RegulationId.fromId(item.regulation3_id).textJp }}
                      </div>
                      <div v-if="item.regulation4_id">
                        {{ RegulationId.fromId(item.regulation4_id).textJp }}
                      </div>
                      <div v-if="item.regulation5_id">
                        {{ RegulationId.fromId(item.regulation5_id).textJp }}
                      </div>
                    </td>
                    <td v-if="isEditing">
                      <v-btn
                        @click="
                          openEditSection15Modal();
                          section15Index = index;
                          parseSection15(item);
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
                      <v-btn
                        v-if="!item.deleted_at"
                        @click="
                          openDeleteSection15Modal();
                          section15Index = index;
                        "
                        :disabled="!isEditing || !!item.deleted_at"
                        x-small
                        fab
                        depressed
                        outlined
                        color="error"
                      >
                        <v-icon>mdi-delete</v-icon>
                      </v-btn>
                      <v-btn
                        v-else
                        :disabled="!isEditing || !item.deleted_at"
                        @click="
                          section15Index = index;
                          openRescueSection15Modal();
                        "
                        x-small
                        fab
                        depressed
                        outlined
                        color="primary"
                      >
                        <v-icon>mdi-delete-clock-outline</v-icon>
                      </v-btn>
                    </td>
                  </tr>
                </template>
                <template v-slot:foot v-if="isEditing">
                  <tr>
                    <td colspan="5">
                      <v-btn
                        block
                        outlined
                        color="primary"
                        width="100%"
                        @click="
                          newSection15.applicable = true;
                          openAddSection15Modal();
                        "
                      >
                        <v-icon> mdi-plus </v-icon>該当する法令を追加
                      </v-btn>
                    </td>
                  </tr>
                </template>
              </v-data-table>
            </div>
          </v-expansion-panel-content>
        </v-expansion-panel>
      </v-expansion-panels>
    </template>
    <template>
      <v-expansion-panels readonly multiple flat v-model="expanded">
        <v-expansion-panel>
          <v-expansion-panel-header>
            <span class="font-weight-bold"
              >{{ products[productIndex]?.name }}が<span
                style="color: red; flex: initial"
                >非該当</span
              >の法令</span
            >
          </v-expansion-panel-header>
          <v-expansion-panel-content class="pt-3 primary-bg">
            <div class="detail-table">
              <v-data-table
                :headers="headerSection15NotApplicable"
                :items="section15"
                :items-per-page="section15.length"
                hide-default-footer
                no-data-text="データが登録されていません"
                data-cy="sds_table_section3_admin_section3_data-table"
              >
                <template v-slot:item="{ item, index }">
                  <tr v-show="!item.applicable">
                    <td>
                      <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
                        {{
                          item.material_list.filter((x) => !x.deleted_at)
                            .map((x) => x.material_name)
                            .join(', ')
                        }}
                      </span>
                    </td>
                    <td>
                      <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
                        {{
                          item.material_list.filter((x) => !x.deleted_at)
                            .map((x) =>
                              x.cas_list.filter((y) => !y.deleted_at)
                                .map((cas) => cas.cas_number)
                                .join(', ')
                            )
                            .join(', ')
                        }}
                      </span>
                    </td>
                    <td>
                      <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
                        <div v-if="item.law_id">
                          {{ LawId.fromId(item.law_id).textJp }}
                        </div>
                        <div v-if="item.regulation1_id">
                          {{ RegulationId.fromId(item.regulation1_id).textJp }}
                        </div>
                        <div v-if="item.regulation2_id">
                          {{ RegulationId.fromId(item.regulation2_id).textJp }}
                        </div>
                        <div v-if="item.regulation3_id">
                          {{ RegulationId.fromId(item.regulation3_id).textJp }}
                        </div>
                        <div v-if="item.regulation4_id">
                          {{ RegulationId.fromId(item.regulation4_id).textJp }}
                        </div>
                        <div v-if="item.regulation5_id">
                          {{ RegulationId.fromId(item.regulation5_id).textJp }}
                        </div>
                      </span>
                    </td>
                    <td v-if="isEditing">
                      <v-btn
                        @click="
                          openEditSection15Modal();
                          section15Index = index;
                          parseSection15(item);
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
                      <v-btn
                        v-if="!item.deleted_at"
                        :disabled="!isEditing || !!item.deleted_at"
                        @click="
                          openDeleteSection15Modal();
                          section15Index = index;
                        "
                        x-small
                        fab
                        depressed
                        outlined
                        color="error"
                      >
                        <v-icon>mdi-delete</v-icon>
                      </v-btn>
                      <v-btn
                        v-else
                        :disabled="!isEditing || !item.deleted_at"
                        @click="
                          section15Index = index;
                          openRescueSection15Modal();
                        "
                        x-small
                        fab
                        depressed
                        outlined
                        color="primary"
                      >
                        <v-icon>mdi-delete-clock-outline</v-icon>
                      </v-btn>
                    </td>
                  </tr>
                </template>
                <template v-slot:foot v-if="isEditing">
                  <tr>
                    <td colspan="5">
                      <v-btn
                        block
                        outlined
                        color="primary"
                        width="100%"
                        @click="
                          newSection15.applicable = false;
                          openAddSection15Modal();
                        "
                      >
                        <v-icon> mdi-plus </v-icon>非該当の法令を追加
                      </v-btn>
                    </td>
                  </tr>
                </template>
              </v-data-table>
            </div>
          </v-expansion-panel-content>
        </v-expansion-panel>
      </v-expansion-panels>
    </template>
    <v-dialog
      v-if="isEditing && modalDeleteSection15"
      v-model="modalDeleteSection15"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第15章のデータを削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データに削除フラグが付与されます。<br />
          付与された削除フラグは、画面上部の「保存」をクリックすることでデータベースに反映されます。<br />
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
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteSection15Modal()">
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && modalRescueSection15"
      v-model="modalRescueSection15"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第15章のデータの削除フラグを外しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除フラグを外す」をクリックすると、データに付与された削除フラグが外されます。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueSection15Modal()">
            戻る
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
            削除フラグを外す
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && modalAddSection15"
      v-model="modalAddSection15"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          法令の入力を行なってください
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection15Form
            :isValid.sync="isValidAddForm"
            :isEditing="isEditing"
            :lawId.sync="newSection15.law_id"
            :regulation1Id.sync="newSection15.regulation1_id"
            :regulation2Id.sync="newSection15.regulation2_id"
            :regulation3Id.sync="newSection15.regulation3_id"
            :regulation4Id.sync="newSection15.regulation4_id"
            :regulation5Id.sync="newSection15.regulation5_id"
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
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled = "!isValidAddForm"
            @click="
              closeAddSection15Modal();
              addSection15();
              clearNewSection15Form();
            "
          >
            変更する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && modalEditSection15"
      v-model="modalEditSection15"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          編集を行なってください
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <SdsSection15Form
            :isValid.sync="isValidEditForm"
            :isEditing="isEditing"
            :lawId.sync="updatedSection15.law_id"
            :regulation1Id.sync="updatedSection15.regulation1_id"
            :regulation2Id.sync="updatedSection15.regulation2_id"
            :regulation3Id.sync="updatedSection15.regulation3_id"
            :regulation4Id.sync="updatedSection15.regulation4_id"
            :regulation5Id.sync="updatedSection15.regulation5_id"
            :applicable.sync="updatedSection15.applicable"
          />
        </template>
        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="
              closeEditSection15Modal();
              clearNewSection15Form();
            "
          >
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled = "!isValidEditForm"
            @click="
              closeEditSection15Modal();
              editSection15();
              clearNewSection15Form();
            "
          >
            変更する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-form>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import {
  onMounted,
  PropType,
  reactive,
  ref,
} from 'vue';

import {
  SdsProduct,
  SdsSection15,
  SdsSection15Cas,
  SdsSection15Material,
} from '@/interfaces/model/general/sds';
import {
  LawId,
  RegulationId,
} from '@/lib/enum';
import { NewSdsSection15 } from '@/lib/constructor/model/general/sds';
import SdsSection15Form from '@/views/components/views/sds/SdsSection15Form.vue';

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
});

const headerSection15Applicable = [
  { text: '成分名', value: 'materialName', sortable: false },
  { text: 'CAS番号', value: 'casNumber', sortable: false },
  { text: '該当する法令', value: 'law', sortable: false },
  { text: '', value: 'action', sortable: false },
];

const headerSection15NotApplicable = [
  { text: '成分名', value: 'materialName', sortable: false },
  { text: 'CAS番号', value: 'casNumber', sortable: false },
  { text: '該当しない(非該当)法令', value: 'law', sortable: false },
  { text: '', value: 'action', sortable: false },
];

const form = ref<any | null>(null);
const expanded = ref<Array<number>>([0]);
const modalAddSection15 = ref<boolean>(false);
const modalDeleteSection15 = ref<boolean>(false);
const modalRescueSection15 = ref<boolean>(false);
const modalEditSection15 = ref<boolean>(false);
const isValidAddForm = ref<boolean>(false);
const isValidEditForm = ref<boolean>(false);

const newSection15 = reactive({...NewSdsSection15})
const updatedSection15 = reactive({...NewSdsSection15})

const section15Index = ref<number>(0);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:section15', data: Array<SdsSection15>): void;
}>();

const parseSection15 = (section15: SdsSection15): void => {
  updatedSection15.id = section15.id;
  updatedSection15.sds_id = section15.sds_id;
  updatedSection15.sds_product_id = section15.sds_product_id;
  updatedSection15.applicable = section15.applicable;
  updatedSection15.material_list = structuredClone(section15.material_list);
  updatedSection15.law_id = section15.law_id;
  updatedSection15.text = section15.text;
  updatedSection15.regulation1_id = section15.regulation1_id;
  updatedSection15.regulation2_id = section15.regulation2_id;
  updatedSection15.regulation3_id = section15.regulation3_id;
  updatedSection15.regulation4_id = section15.regulation4_id;
  updatedSection15.regulation5_id = section15.regulation5_id;
};

const editSection15 = () => {
  const data = [...structuredClone(props.section15)];
  data[section15Index.value] = structuredClone(updatedSection15);

  emits('update:section15', data);
};

const addSection15 = (): void => {
  const data: Array<SdsSection15> = structuredClone(props.section15);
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
    created_at: DateTime.utc().toString(),
    updated_at: DateTime.utc().toString(),
    deleted_at: null,
    material_list: [],
  });

  emits('update:section15', data);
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
  data[section15Index.value].deleted_at = DateTime.utc().toString();
  data[section15Index.value].material_list.forEach((material: SdsSection15Material) => {
    material.deleted_at = DateTime.utc().toString();
    material.cas_list.forEach((cas: SdsSection15Cas) => {
      cas.deleted_at = DateTime.utc().toString();
    });
  });

  emits('update:section15', data);
};

const rescueSection15Data = (): void => {
  const data = props.section15;
  data[section15Index.value].deleted_at = null;
  data[section15Index.value].material_list.forEach((material: SdsSection15Material) => {
    material.deleted_at = null;
    material.cas_list.forEach((cas: SdsSection15Cas) => {
      cas.deleted_at = null;
    });
  });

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
</script>
