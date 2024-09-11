<template>
  <div>
    <v-expansion-panels v-model="expanded" readonly multiple flat>
      <v-expansion-panel>
        <v-expansion-panel-content class="primary-bg">
          <v-data-table
            :headers="headerSection9"
            :items="flashPointList"
            :items-per-page="flashPointList.length"
            hide-default-footer
            no-data-text="データが登録されていません"
            data-cy="sds_table_section3_admin_section9_data-table"
            class="primary-bg"
          >
            <template #item.flashPoint="{ item }">
              <div
                :style="{
                  textDecoration: item.deleted_at ? 'line-through' : 'none',
                }"
              >
                {{ parseFlashPoint(item) }}
              </div>
            </template>
            <template #item.flashPointMeasurement="{ item }">
              <div
                :style="{
                  textDecoration: item.deleted_at ? 'line-through' : 'none',
                }"
              >
                {{ item.measurement_method }}
              </div>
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
                  flashPointIndex = index;
                  openEditFlashPointModal();
                  bindFlashPoint();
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
                  openDeleteFlashPointModal();
                  flashPointIndex = index;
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
                  flashPointIndex = index;
                  openRescueFlashPointModal();
                "
              >
                <v-icon>mdi-delete-clock-outline</v-icon>
              </v-btn>
            </template>
            <template #foot>
              <tr>
                <td colspan="8">
                  <v-btn
                    v-if="isEditing"
                    block
                    outlined
                    color="primary"
                    width="100%"
                    @click="openNewFlashPointModal"
                  >
                    <v-icon> mdi-plus </v-icon>沸点を追加
                  </v-btn>
                </td>
              </tr>
            </template>
          </v-data-table>
        </v-expansion-panel-content>
      </v-expansion-panel>
    </v-expansion-panels>
    <v-dialog v-if="isEditing" v-model="modalDeleteFlashPoint" width="500">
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
              deleteFlashPoint();
              closeDeleteFlashPointModal();
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteFlashPointModal">
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalRescueFlashPoint" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第9章のデータの削除フラグを外しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除フラグを外す」をクリックすると、データに付与された削除フラグが外されます。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueFlashPointModal">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueFlashPoint();
              closeRescueFlashPointModal();
            "
          >
            削除フラグを外す
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditFlashPoint">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第9章のデータを編集してください
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          <SdsSection9FlashPointForm
            :is-editing="isEditing"
            :is-valid.sync="isValidUpdatedFlashPoint"
            :unit-id.sync="updatedFlashPoint.unit_id"
            :flash-point-min.sync="updatedFlashPoint.flash_point_min"
            :flash-point-max.sync="updatedFlashPoint.flash_point_max"
            :flash-point-inequality-sign.sync="
              updatedFlashPoint.flash_point_inequality_sign
            "
            :measurement-method.sync="updatedFlashPoint.measurement_method"
          />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditFlashPointModal">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidUpdatedFlashPoint"
            @click="
              editFlashPoint();
              closeEditFlashPointModal();
            "
          >
            変更する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalNewFlashPoint">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          引火点のデータを作成してください
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          <v-container>
            <v-row>
              <v-col>
                <SdsSection9FlashPointForm
                  :is-editing="isEditing"
                  :is-valid.sync="isValidNewFlashPoint"
                  :unit-id.sync="newFlashPoint.unit_id"
                  :flash-point-min.sync="newFlashPoint.flash_point_min"
                  :flash-point-max.sync="newFlashPoint.flash_point_max"
                  :flash-point-inequality-sign.sync="
                    newFlashPoint.flash_point_inequality_sign
                  "
                  :measurement-method.sync="newFlashPoint.measurement_method"
                />
              </v-col>
            </v-row>
          </v-container>
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeNewFlashPointModal">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidNewFlashPoint"
            @click="
              addFlashPoint();
              closeNewFlashPointModal();
              clearNewForm();
            "
          >
            追加する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { PropType, reactive, ref } from 'vue';
import { SdsSection9FlashPoint } from '@/interfaces/model/general/sds';
import { NewSdsSection9FlashPoint } from '@/lib/constructor/model/general/sds';
import { TEMPERATURE_MINIMUM, TEMPERATURE_MAXIMUM } from '@/lib/constant';
import SdsSection9FlashPointForm from '@/views/dashboard/sdsDrawer/forms/SdsSection9FlashPointForm.vue';
import { TemparatureUnitId } from '@/lib/enum';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  flashPointList: {
    type: Array as PropType<Array<SdsSection9FlashPoint>>,
    required: true,
    default: () => [],
  },
});

const headerSection9 = [
  { text: '引火点', value: 'flashPoint', sortable: false },
  {
    text: '計測方法・測定方法・方法',
    value: 'flashPointMeasurement',
    sortable: false,
  },
  { text: '', value: 'action', sortable: false },
];

const isValidNewFlashPoint = ref<boolean>(false);
const isValidUpdatedFlashPoint = ref<boolean>(false);
const expanded = ref<Array<number>>([0]);

const newFlashPoint = reactive<SdsSection9FlashPoint>(
  structuredClone(NewSdsSection9FlashPoint)
);
const updatedFlashPoint = reactive<SdsSection9FlashPoint>(
  structuredClone(NewSdsSection9FlashPoint)
);

const flashPointIndex = ref<number>(0);

const modalDeleteFlashPoint = ref<boolean>(false);
const modalRescueFlashPoint = ref<boolean>(false);
const modalEditFlashPoint = ref<boolean>(false);
const modalNewFlashPoint = ref<boolean>(false);

const openNewFlashPointModal = (): void => {
  modalNewFlashPoint.value = true;
};

const closeNewFlashPointModal = (): void => {
  modalNewFlashPoint.value = false;
};

const openDeleteFlashPointModal = (): void => {
  modalDeleteFlashPoint.value = true;
};

const closeDeleteFlashPointModal = (): void => {
  modalDeleteFlashPoint.value = false;
};

const openRescueFlashPointModal = (): void => {
  modalRescueFlashPoint.value = true;
};

const closeRescueFlashPointModal = (): void => {
  modalRescueFlashPoint.value = false;
};

const openEditFlashPointModal = (): void => {
  modalEditFlashPoint.value = true;
};

const closeEditFlashPointModal = (): void => {
  modalEditFlashPoint.value = false;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:flashPointList', data: Array<SdsSection9FlashPoint>): void;
}>();

const bindFlashPoint = () => {
  updatedFlashPoint.id = props.flashPointList[flashPointIndex.value].id;
  updatedFlashPoint.sds_id = props.flashPointList[flashPointIndex.value].sds_id;
  updatedFlashPoint.sds_product_id =
    props.flashPointList[flashPointIndex.value].sds_product_id;
  updatedFlashPoint.flash_point =
    props.flashPointList[flashPointIndex.value].flash_point;
  updatedFlashPoint.flash_point_min =
    props.flashPointList[flashPointIndex.value].flash_point_min;
  updatedFlashPoint.flash_point_max =
    props.flashPointList[flashPointIndex.value].flash_point_max;
  updatedFlashPoint.flash_point_inequality_sign =
    props.flashPointList[flashPointIndex.value].flash_point_inequality_sign;
  updatedFlashPoint.unit_id =
    props.flashPointList[flashPointIndex.value].unit_id;
  updatedFlashPoint.measurement_method =
    props.flashPointList[flashPointIndex.value].measurement_method;
};

const clearNewForm = () => {
  newFlashPoint.flash_point = '';
  newFlashPoint.flash_point_inequality_sign = 1;
  newFlashPoint.flash_point_min = 0;
  newFlashPoint.flash_point_max = 0;
  newFlashPoint.unit_id = TemparatureUnitId.CELSIUS.value;
  newFlashPoint.measurement_method = '';
};

const addFlashPoint = () => {
  switch (newFlashPoint.flash_point_inequality_sign) {
    case 0:
      newFlashPoint.flash_point_min = TEMPERATURE_MINIMUM;
      newFlashPoint.flash_point_max = TEMPERATURE_MAXIMUM;
      break;
    case 1:
      newFlashPoint.flash_point_max = newFlashPoint.flash_point_min;
      break;
    case 2:
      newFlashPoint.flash_point_max = TEMPERATURE_MAXIMUM;
      break;
    case 3:
      newFlashPoint.flash_point_max = TEMPERATURE_MAXIMUM;
      break;
    case 4:
      newFlashPoint.flash_point_min = TEMPERATURE_MINIMUM;
      break;
    case 5:
      newFlashPoint.flash_point_min = TEMPERATURE_MINIMUM;
      break;
    case 6:
      break;
    case 7:
      break;
    case 8:
      break;
    case 9:
      break;
    default:
      break;
  }
  const data: Array<SdsSection9FlashPoint> = [...props.flashPointList];
  data.push(structuredClone(newFlashPoint));

  emits('update:flashPointList', data);
};

const editFlashPoint = () => {
  switch (updatedFlashPoint.flash_point_inequality_sign) {
    case 0:
      updatedFlashPoint.flash_point_min = TEMPERATURE_MINIMUM;
      updatedFlashPoint.flash_point_max = TEMPERATURE_MAXIMUM;
      break;
    case 1:
      updatedFlashPoint.flash_point_max = updatedFlashPoint.flash_point_min;
      break;
    case 2:
      updatedFlashPoint.flash_point_max = TEMPERATURE_MAXIMUM;
      break;
    case 3:
      updatedFlashPoint.flash_point_max = TEMPERATURE_MAXIMUM;
      break;
    case 4:
      updatedFlashPoint.flash_point_min = TEMPERATURE_MINIMUM;
      break;
    case 5:
      updatedFlashPoint.flash_point_min = TEMPERATURE_MINIMUM;
      break;
    case 6:
      break;
    case 7:
      break;
    case 8:
      break;
    case 9:
      break;
    default:
      break;
  }
  const data: Array<SdsSection9FlashPoint> = [...props.flashPointList];
  data[flashPointIndex.value] = structuredClone(updatedFlashPoint);

  emits('update:flashPointList', data);
};

const deleteFlashPoint = (): void => {
  const data: Array<SdsSection9FlashPoint> = [...props.flashPointList];
  data[flashPointIndex.value].deleted_at = DateTime.utc().toString();

  emits('update:flashPointList', data);
};

const rescueFlashPoint = (): void => {
  const data: Array<SdsSection9FlashPoint> = [...props.flashPointList];
  data[flashPointIndex.value].deleted_at = null;

  emits('update:flashPointList', data);
};

const parseFlashPoint = (fp: SdsSection9FlashPoint): string => {
  let parsedFlashPoint = '';
  const unit = TemparatureUnitId.fromId(fp.unit_id).text;

  switch (fp.flash_point_inequality_sign) {
    case 1:
      parsedFlashPoint = `${fp.flash_point_min}${unit}と等しい(=)`;
      break;
    case 2:
      parsedFlashPoint = `${fp.flash_point_min}${unit}以上(≧)`;
      break;
    case 3:
      parsedFlashPoint = `${fp.flash_point_min}${unit}より大きい(>)`;
      break;
    case 4:
      parsedFlashPoint = `${fp.flash_point_max}${unit}以下(≦)`;
      break;
    case 5:
      parsedFlashPoint = `${fp.flash_point_max}${unit}未満(<)`;
      break;
    case 6:
      parsedFlashPoint = `${fp.flash_point_min}${unit}以上(≧), ${fp.flash_point_max}${unit}以下(≦)`;
      break;
    case 7:
      parsedFlashPoint = `${fp.flash_point_min}${unit}以上(≧), ${fp.flash_point_max}${unit}未満(<)`;
      break;
    case 8:
      parsedFlashPoint = `${fp.flash_point_min}${unit}より大きい(>), ${fp.flash_point_max}${unit}以下(≦)`;
      break;
    case 9:
      parsedFlashPoint = `${fp.flash_point_min}${unit}より大きい(>), ${fp.flash_point_max}${unit}未満(<)`;
      break;
    default:
      break;
  }

  return parsedFlashPoint;
};
</script>

<style scoped>
.text-field-input-right >>> input {
  text-align: right;
}
</style>
