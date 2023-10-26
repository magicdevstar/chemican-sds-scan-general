<template>
  <div>
    <template>
      <v-expansion-panels readonly multiple flat v-model="expanded">
        <v-expansion-panel>
          <v-expansion-panel-header>
            <span class="font-weight-bold"
              >{{ products[productIndex]?.name }}の物理的及び化学的性質</span
            >
          </v-expansion-panel-header>
          <v-divider></v-divider>
          <v-expansion-panel-content class="pt-3 primary-bg">
            <div class="detail-table">
              <v-data-table
                :headers="headerSection9"
                :items="section9"
                :items-per-page="section9.length"
                hide-default-footer
                no-data-text="データが登録されていません"
                data-cy="sds_table_section3_admin_section9_data-table"
              >
                <template v-slot:item.condition="{ item }">
                  <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
                    {{ item.condition }}
                  </span>
                </template>
                <template v-slot:item.physicalCondition="{ item }">
                  <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
                    {{ item.physical_condition }}
                  </span>
                </template>
                <template v-slot:item.form="{ item }">
                  <span :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }">
                    {{ item.form }}
                  </span>
                </template>
                <template v-slot:item.action="{ item, index }" v-if="isEditing">
                  <v-btn
                    @click="
                      section9Index = index;
                      openEditSection9Modal();
                      bindSection9();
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
                      openDeleteSection9Modal();
                      section9Index = index;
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
                      section9Index = index;
                      openRescueSection9Modal();
                    "
                    x-small
                    fab
                    depressed
                    outlined
                    color="primary"
                  >
                    <v-icon>mdi-delete-clock-outline</v-icon>
                  </v-btn>
                </template>
                <template v-slot:foot>
                  <tr>
                    <td colspan="8">
                      <v-btn
                        v-if="isEditing"
                        block
                        outlined
                        color="primary"
                        width="100%"
                        @click="openAddSection9Modal"
                      >
                        <v-icon> mdi-plus </v-icon>物理的・化学的性質を追加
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
    <v-dialog v-if="isEditing" v-model="modalDeleteSection9" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          本当に削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteSection9();
              closeDeleteSection9Modal();
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteSection9Modal">
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalRescueSection9" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第9章のデータの削除フラグを外しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除フラグを外す」をクリックすると、データに付与された削除フラグが外されます。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueSection9Modal">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueSection9();
              closeRescueSection9Modal();
            "
          >
            削除フラグを外す
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalAddSection9">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          追加する第9章のデータを入力してください
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          <SdsSection9Form
            :isValid.sync="isValidNewSection9"
            :isEditing="isEditing"
            :condition.sync="newSection9.condition"
            :physicalCondition.sync="newSection9.physical_condition"
            :form.sync="newSection9.form"
          />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeAddSection9Modal">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidNewSection9"
            @click="
              addSection9();
              clearNewSection9Form();
              closeAddSection9Modal();
            "
          >
            追加する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditSection9">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第9章のデータを編集してください
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          <SdsSection9Form
            :isValid.sync="isValidUpdatedSection9"
            :isEditing="isEditing"
            :condition.sync="updatedSection9.condition"
            :physicalCondition.sync="updatedSection9.physical_condition"
            :form.sync="updatedSection9.form"
          />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditSection9Modal">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidUpdatedSection9"
            @click="
              editSection9();
              closeEditSection9Modal();
            "
          >
            変更する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import {
  PropType,
  reactive,
  ref,
} from 'vue'

import {
  SdsProduct,
  SdsSection9,
} from '@/interfaces/model/general/sds';
import { NewSdsSection9 } from '@/lib/constructor/model/general/sds';
import SdsSection9Form from '@/views/components/views/sds/SdsSection9Form.vue';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  section9: {
    type: Array as PropType<Array<SdsSection9>>,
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

const headerSection9 = [
  { text: '外観', value: 'condition', sortable: false },
  { text: '物理的状態', value: 'physicalCondition', sortable: false },
  { text: '形状・性状', value: 'form', sortable: false },
  { text: '', value: 'action', sortable: false },
];

const isValidUpdatedSection9 = ref<boolean>(false);
const isValidNewSection9 = ref<boolean>(false);
const expanded = ref<Array<number>>([0]);

const newSection9 = reactive<SdsSection9>(structuredClone(NewSdsSection9))
const updatedSection9 = reactive<SdsSection9>(structuredClone(NewSdsSection9))

const section9Index = ref<number>(0);

const modalAddSection9 = ref<boolean>(false);
const modalDeleteSection9 = ref<boolean>(false);
const modalRescueSection9 = ref<boolean>(false);
const modalEditSection9 = ref<boolean>(false);

const openAddSection9Modal = (): void => {
  modalAddSection9.value = true;
};

const closeAddSection9Modal = (): void => {
  modalAddSection9.value = false;
};

const openDeleteSection9Modal = (): void => {
  modalDeleteSection9.value = true;
};

const closeDeleteSection9Modal = (): void => {
  modalDeleteSection9.value = false;
};

const openRescueSection9Modal = (): void => {
  modalRescueSection9.value = true;
};

const closeRescueSection9Modal = (): void => {
  modalRescueSection9.value = false;
};

const openEditSection9Modal = (): void => {
  modalEditSection9.value = true;
};

const closeEditSection9Modal = (): void => {
  modalEditSection9.value = false;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:section9', data: Array<SdsSection9>): void;
}>();

const bindSection9 = () => {
  updatedSection9.id = props.section9[section9Index.value].id;
  updatedSection9.sds_id = props.section9[section9Index.value].sds_id;
  updatedSection9.condition = props.section9[section9Index.value].condition;
  updatedSection9.physical_condition = props.section9[section9Index.value].physical_condition;
  updatedSection9.form = props.section9[section9Index.value].form;
  updatedSection9.measurement_method = props.section9[section9Index.value].measurement_method;
  updatedSection9.created_at = props.section9[section9Index.value].created_at;
  updatedSection9.updated_at = props.section9[section9Index.value].updated_at;
  updatedSection9.deleted_at = props.section9[section9Index.value].deleted_at;
};

const clearNewSection9Form = () => {
  newSection9.id = 0;
  newSection9.sds_product_id = 0;
  newSection9.sds_id = '';
  newSection9.condition = '';
  newSection9.physical_condition = '';
  newSection9.form = '';
  newSection9.measurement_method = '';
  newSection9.deleted_at = null;
};

const addSection9 = () => {
  const data: Array<SdsSection9> = [...props.section9];
  data.push(structuredClone(newSection9));

  emits('update:section9', data);
};

const editSection9 = () => {
  const data: Array<SdsSection9> = [...props.section9];
  data[section9Index.value].condition = updatedSection9.condition;
  data[section9Index.value].physical_condition = updatedSection9.physical_condition;
  data[section9Index.value].form = updatedSection9.form;
  data[section9Index.value].measurement_method = updatedSection9.measurement_method;
  
  emits('update:section9', data);
};

const deleteSection9 = (): void => {
  const data = props.section9;
  data[section9Index.value].deleted_at = DateTime.utc().toString();

  emits('update:section9', data);
};

const rescueSection9 = (): void => {
  const data = props.section9;
  data[section9Index.value].deleted_at = null;

  emits('update:section9', data);
};

</script>
<style scoped>
.text-field-input-right >>> input {
  text-align: right;
}
</style>
