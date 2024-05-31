<template>
  <v-form class="sds-table-section1 flex-table-container">
    <v-divider></v-divider>
    <v-expansion-panels readonly multiple flat v-model="expanded">
      <v-expansion-panel>
        <v-divider></v-divider>
        <v-expansion-panel-content class="pt-3 primary-bg">
          <div class="detail-table" style="overflow-x: auto;">
            <table style="width: 135%; text-align: left;">
              <thead>
                <tr>
                  <th style="width: 40%;">法令</th>
                  <th style="width: 40%;">細則</th>
                  <th style="width: 15%;">フラグ<br>(該当/非該当)</th>
                  <th style="width: 25%;">該当する記述</th>
                  <th style="width: 15%;"></th>
                </tr>
              </thead>
              <tbody
                v-for="(s15, index) in section15"
                :key="index"
              >
                <tr :style="{ textDecoration: s15.deleted_at ? 'line-through' : 'none' }">
                  <td>
                    <div v-if="s15.law_id">{{ LawId.fromId(s15.law_id).textJp }}</div>
                  </td>
                  <td>
                    <div v-if="s15.regulation1_id">{{ RegulationId.fromId(s15.regulation1_id).textJp }}</div>
                    <div v-if="s15.regulation2_id">{{ RegulationId.fromId(s15.regulation2_id).textJp }}</div>
                    <div v-if="s15.regulation3_id">{{ RegulationId.fromId(s15.regulation3_id).textJp }}</div>
                    <div v-if="s15.regulation4_id">{{ RegulationId.fromId(s15.regulation4_id).textJp }}</div>
                    <div v-if="s15.regulation5_id">{{ RegulationId.fromId(s15.regulation5_id).textJp }}</div>
                  </td>
                  <td>
                    <v-chip color="primary" v-if="s15.applicable" label>該当</v-chip>
                    <v-chip color="error" v-else label>非該当</v-chip>
                  </td>
                  <td>{{ s15.text }}</td>
                  <td>
                    <v-btn
                      @click="
                        openEditSection15Modal();
                        section15Index = index;
                        parseSection15(s15);
                      "
                      :disabled="!isEditing || !!s15.deleted_at"
                      x-small
                      fab
                      depressed
                      color="primary"
                      class="mr-2"
                    >
                      <v-icon>mdi-pencil</v-icon>
                    </v-btn>
                    <v-btn
                      v-if="!s15.deleted_at"
                      @click="
                        openDeleteSection15Modal();
                        section15Index = index;
                      "
                      :disabled="!isEditing || !!s15.deleted_at"
                      x-small
                      fab
                      depressed
                      color="error"
                    >
                      <v-icon>mdi-minus</v-icon>
                    </v-btn>
                    <v-btn
                      v-else
                      :disabled="!isEditing || !s15.deleted_at"
                      @click="
                        section15Index = index;
                        openRescueSection15Modal();
                      "
                      x-small
                      fab
                      depressed
                      color="primary"
                    >
                      <v-icon>mdi-delete-clock-outline</v-icon>
                    </v-btn>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <v-btn v-if="isEditing"
              style="background-color:#EEEEEE"
              block
              outlined
              color="primary"
              @click="
                newSection15.applicable = true;
                openAddSection15Modal();
              "
            >
              <v-icon>mdi-plus</v-icon>該当する法令を追加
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
          <v-btn color="cancel" text @click="closeDeleteSection15Modal()">戻る</v-btn>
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
          第15章のデータの削除フラグを外しますか
        </v-card-title>
        <v-divider></v-divider>
        <v-card-text>
          「削除フラグを外す」をクリックすると、データに付与された削除フラグが外されます。<br />
        </v-card-text>
        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueSection15Modal()">戻る</v-btn>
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
    <v-dialog v-if="isEditing && modalEditSection15" v-model="modalEditSection15" width="1200">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          編集を行なってください
        </v-card-title>
        <v-divider></v-divider>
        <SdsSection15Form
          :isValid.sync="isValidUpdateForm"
          :isEditing="isEditing"
          :applicable.sync="updatedSection15.applicable"
          :lawId.sync="updatedSection15.law_id"
          :regulation1Id.sync="updatedSection15.regulation1_id"
          :regulation2Id.sync="updatedSection15.regulation2_id"
          :regulation3Id.sync="updatedSection15.regulation3_id"
          :regulation4Id.sync="updatedSection15.regulation4_id"
          :regulation5Id.sync="updatedSection15.regulation5_id"
          :text.sync="updatedSection15.text"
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
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidUpdateForm"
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
  </v-form>
</template>

<script setup lang="ts">
import { cloneDeep } from 'lodash';
import { DateTime } from 'luxon';
import {
  onMounted,
  onUpdated,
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
import { NewSdsSection15 } from '@/lib/constructor/model/general/sds';
import { LawId, RegulationId } from '@/lib/enum';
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

const isValid = ref<boolean>(false);
const isValidUpdateForm = ref<boolean>(false);
const isValidAddForm = ref<boolean>(false);
const form = ref<any | null>(null);
const newSdsSection15Form = ref();
const expanded = ref<Array<number>>([0]);
const modalDeleteSection15 = ref<boolean>(false);
const modalRescueSection15 = ref<boolean>(false);
const modalEditSection15 = ref<boolean>(false);
const modalAddSection15 = ref<boolean>(false);

const newSdsSection15List = ref<Array<SdsSection15>>([]);

const newSection15 = reactive({...NewSdsSection15})
const updatedSection15 = reactive({...NewSdsSection15})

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
  const data = [...cloneDeep(props.section15)];

  data[section15Index.value].applicable = updatedSection15.applicable;
  data[section15Index.value].law_id = updatedSection15.law_id;
  data[section15Index.value].regulation1_id = updatedSection15.regulation1_id;
  data[section15Index.value].regulation2_id = updatedSection15.regulation2_id;
  data[section15Index.value].regulation3_id = updatedSection15.regulation3_id;
  data[section15Index.value].regulation4_id = updatedSection15.regulation4_id;
  data[section15Index.value].regulation5_id = updatedSection15.regulation5_id;
  data[section15Index.value].text = updatedSection15.text;
  data[section15Index.value].material_list = structuredClone(updatedSection15.material_list);

  emits('update:section15', data);
};

const addSection15 = () => {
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

onUpdated((): void => {
  newSdsSection15Form.value
});
</script>