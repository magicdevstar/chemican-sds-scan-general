<template>
  <div>
    <v-expansion-panels v-model="expanded" readonly multiple flat>
      <v-expansion-panel>
        <v-expansion-panel-content class="pt-3 primary-bg">
          <v-data-table
            :headers="headerSection9"
            :items="boilingPointList"
            :items-per-page="boilingPointList.length"
            hide-default-footer
            :no-data-text="$t(sharedMessages.noDataText)"
            data-cy="sds_table_section3_admin_section9_data-table"
            class="primary-bg"
          >
            <template #item.boilingPoint="{ item }">
              <div
                :style="{
                  textDecoration: item.deleted_at ? 'line-through' : 'none',
                }"
              >
                {{ parseBoilingPoint(item) }}
              </div>
            </template>
            <template #item.boilingPointMeasurement="{ item }">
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
                  boilingPointIndex = index;
                  openEditBoilingPointModal();
                  bindBoilingPoint();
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
                  openDeleteBoilingPointModal();
                  boilingPointIndex = index;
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
                  boilingPointIndex = index;
                  openRescueBoilingPointModal();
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
                    @click="openNewBoilingPointModal"
                  >
                    <v-icon> mdi-plus </v-icon
                    >{{ $t(sharedMessages.addBoilingPoint) }}
                  </v-btn>
                </td>
              </tr>
            </template>
          </v-data-table>
        </v-expansion-panel-content>
      </v-expansion-panel>
    </v-expansion-panels>
    <v-dialog v-if="isEditing" v-model="modalDeleteBoilingPoint" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.confirmDelete) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(sharedMessages.deleteWarning) }}
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteBoilingPoint();
              closeDeleteBoilingPointModal();
            "
          >
            {{ $t(sharedMessages.delete) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteBoilingPointModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalRescueBoilingPoint" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.removeDeleteFlagTitle) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(sharedMessages.rescueWarning) }}
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueBoilingPointModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueBoilingPoint();
              closeRescueBoilingPointModal();
            "
          >
            {{ $t(sharedMessages.removeDeleteFlag) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditBoilingPoint">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editManufacturerData) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          <SdsSection9BoilingPointForm
            :is-editing="isEditing"
            :is-valid.sync="isValidUpdatedBoilingPoint"
            :unit-id.sync="updatedBoilingPoint.unit_id"
            :boiling-point-min.sync="updatedBoilingPoint.boiling_point_min"
            :boiling-point-max.sync="updatedBoilingPoint.boiling_point_max"
            :boiling-point-inequality-sign.sync="
              updatedBoilingPoint.boiling_point_inequality_sign
            "
            :measurement-method.sync="updatedBoilingPoint.measurement_method"
          />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditBoilingPointModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidUpdatedBoilingPoint"
            @click="
              editBoilingPoint();
              closeEditBoilingPointModal();
            "
          >
            {{ $t(sharedMessages.change) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalNewBoilingPoint">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(m.registerData) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          <SdsSection9BoilingPointForm
            :is-editing="isEditing"
            :is-valid.sync="isValidNewBoilingPoint"
            :unit-id.sync="newBoilingPoint.unit_id"
            :boiling-point-min.sync="newBoilingPoint.boiling_point_min"
            :boiling-point-max.sync="newBoilingPoint.boiling_point_max"
            :boiling-point-inequality-sign.sync="
              newBoilingPoint.boiling_point_inequality_sign
            "
            :measurement-method.sync="newBoilingPoint.measurement_method"
          />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeNewBoilingPointModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidNewBoilingPoint"
            @click="
              addBoilingPoint();
              clearNewForm();
              closeNewBoilingPointModal();
            "
          >
            {{ $t(sharedMessages.add) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { now } from '@/utils/datetime';
import { PropType, reactive, ref } from 'vue';

import { SdsSection9BoilingPoint } from '@/interfaces/model/general/sds';
import { NewSdsSection9BoilingPoint } from '@/lib/constructor/model/general/sds';
import { TEMPERATURE_MINIMUM, TEMPERATURE_MAXIMUM } from '@/lib/constant';

import SdsSection9BoilingPointForm from '@/views/dashboard/sdsDrawer/forms/SdsSection9BoilingPointForm.vue';
import { TemperatureUnitId } from '@/lib/enum';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  registerData: '沸点のデータを登録してください',
  boilingPoint: '沸点',
});
const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  boilingPointList: {
    type: Array as PropType<Array<SdsSection9BoilingPoint>>,
    required: true,
    default: () => [],
  },
});

const headerSection9 = [
  { text: $t(m.boilingPoint), value: 'boilingPoint', sortable: false },
  {
    text: $t(sharedMessages.measurementMethod),
    value: 'boilingPointMeasurement',
    sortable: false,
  },
  { text: '', value: 'action', sortable: false },
];
const isValidNewBoilingPoint = ref<boolean>(false);
const isValidUpdatedBoilingPoint = ref<boolean>(false);
const expanded = ref<Array<number>>([0]);

const newBoilingPoint = reactive<SdsSection9BoilingPoint>(
  structuredClone(NewSdsSection9BoilingPoint)
);
const updatedBoilingPoint = reactive<SdsSection9BoilingPoint>(
  structuredClone(NewSdsSection9BoilingPoint)
);

const boilingPointIndex = ref<number>(0);

const modalNewBoilingPoint = ref<boolean>(false);
const modalDeleteBoilingPoint = ref<boolean>(false);
const modalRescueBoilingPoint = ref<boolean>(false);
const modalEditBoilingPoint = ref<boolean>(false);

const openNewBoilingPointModal = (): void => {
  modalNewBoilingPoint.value = true;
};

const closeNewBoilingPointModal = (): void => {
  modalNewBoilingPoint.value = false;
};

const openDeleteBoilingPointModal = (): void => {
  modalDeleteBoilingPoint.value = true;
};

const closeDeleteBoilingPointModal = (): void => {
  modalDeleteBoilingPoint.value = false;
};

const openRescueBoilingPointModal = (): void => {
  modalRescueBoilingPoint.value = true;
};

const closeRescueBoilingPointModal = (): void => {
  modalRescueBoilingPoint.value = false;
};

const openEditBoilingPointModal = (): void => {
  modalEditBoilingPoint.value = true;
};

const closeEditBoilingPointModal = (): void => {
  modalEditBoilingPoint.value = false;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:boilingPointList', data: Array<SdsSection9BoilingPoint>): void;
}>();

const bindBoilingPoint = () => {
  updatedBoilingPoint.id = props.boilingPointList[boilingPointIndex.value].id;
  updatedBoilingPoint.sds_id =
    props.boilingPointList[boilingPointIndex.value].sds_id;
  updatedBoilingPoint.sds_product_id =
    props.boilingPointList[boilingPointIndex.value].sds_product_id;
  updatedBoilingPoint.boiling_point_min =
    props.boilingPointList[boilingPointIndex.value].boiling_point_min;
  updatedBoilingPoint.boiling_point_max =
    props.boilingPointList[boilingPointIndex.value].boiling_point_max;
  updatedBoilingPoint.boiling_point_inequality_sign =
    props.boilingPointList[
      boilingPointIndex.value
    ].boiling_point_inequality_sign;
  updatedBoilingPoint.unit_id =
    props.boilingPointList[boilingPointIndex.value].unit_id;
  updatedBoilingPoint.measurement_method =
    props.boilingPointList[boilingPointIndex.value].measurement_method;
};

const clearNewForm = () => {
  newBoilingPoint.boiling_point_inequality_sign = 1;
  newBoilingPoint.boiling_point_min = 0;
  newBoilingPoint.boiling_point_max = 0;
  newBoilingPoint.unit_id = '℃';
  newBoilingPoint.measurement_method = '';
};

const addBoilingPoint = () => {
  switch (newBoilingPoint.boiling_point_inequality_sign) {
    case 0:
      newBoilingPoint.boiling_point_min = TEMPERATURE_MINIMUM;
      newBoilingPoint.boiling_point_max = TEMPERATURE_MAXIMUM;
      break;
    case 1:
      newBoilingPoint.boiling_point_max = newBoilingPoint.boiling_point_min;
      break;
    case 2:
      newBoilingPoint.boiling_point_max = TEMPERATURE_MAXIMUM;
      break;
    case 3:
      newBoilingPoint.boiling_point_max = TEMPERATURE_MAXIMUM;
      break;
    case 4:
      newBoilingPoint.boiling_point_min = TEMPERATURE_MINIMUM;
      break;
    case 5:
      newBoilingPoint.boiling_point_min = TEMPERATURE_MINIMUM;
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
  const data: Array<SdsSection9BoilingPoint> = [...props.boilingPointList];
  data.push(structuredClone(newBoilingPoint));

  emits('update:boilingPointList', data);
};

const editBoilingPoint = () => {
  switch (updatedBoilingPoint.boiling_point_inequality_sign) {
    case 1:
      updatedBoilingPoint.boiling_point_max =
        updatedBoilingPoint.boiling_point_min;
      break;
    case 2:
      updatedBoilingPoint.boiling_point_max = TEMPERATURE_MAXIMUM;
      break;
    case 3:
      updatedBoilingPoint.boiling_point_max = TEMPERATURE_MAXIMUM;
      break;
    case 4:
      updatedBoilingPoint.boiling_point_min = TEMPERATURE_MINIMUM;
      break;
    case 5:
      updatedBoilingPoint.boiling_point_min = TEMPERATURE_MINIMUM;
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
  const data: Array<SdsSection9BoilingPoint> = [...props.boilingPointList];
  data[boilingPointIndex.value] = structuredClone(updatedBoilingPoint);

  emits('update:boilingPointList', data);
};

const deleteBoilingPoint = (): void => {
  const data: Array<SdsSection9BoilingPoint> = [...props.boilingPointList];
  data[boilingPointIndex.value].deleted_at = now().toString();

  emits('update:boilingPointList', data);
};

const rescueBoilingPoint = (): void => {
  const data: Array<SdsSection9BoilingPoint> = [...props.boilingPointList];
  data[boilingPointIndex.value].deleted_at = null;

  emits('update:boilingPointList', data);
};

const parseBoilingPoint = (bp: SdsSection9BoilingPoint): string => {
  let parsedBoilingPoint = '';
  const unit = TemperatureUnitId.fromId(bp.unit_id).text;

  switch (bp.boiling_point_inequality_sign) {
    case 1:
      parsedBoilingPoint = $t(sharedMessages.valuesEqual, {
        value: bp.boiling_point_min,
        unit,
      });
      break;
    case 2:
      parsedBoilingPoint = $t(sharedMessages.valuesGreaterThanOrEqual, {
        value: bp.boiling_point_min,
        unit,
      });
      break;
    case 3:
      parsedBoilingPoint = $t(sharedMessages.valuesGreaterThan, {
        value: bp.boiling_point_min,
        unit,
      });
      break;
    case 4:
      parsedBoilingPoint = $t(sharedMessages.valuesLessThanOrEqual, {
        value: bp.boiling_point_max,
        unit,
      });
      break;
    case 5:
      parsedBoilingPoint = $t(sharedMessages.valuesLessThan, {
        value: bp.boiling_point_max,
        unit,
      });
      break;
    case 6:
      parsedBoilingPoint = $t(sharedMessages.valuesBetweenInclusive, {
        minValue: bp.boiling_point_min,
        maxValue: bp.boiling_point_max,
        unit,
      });
      break;
    case 7:
      parsedBoilingPoint = $t(sharedMessages.valuesBetweenExclusiveInclusive, {
        minValue: bp.boiling_point_min,
        maxValue: bp.boiling_point_max,
        unit,
      });
      break;
    case 8:
      parsedBoilingPoint = $t(sharedMessages.valuesBetweenExclusive, {
        minValue: bp.boiling_point_min,
        maxValue: bp.boiling_point_max,
        unit,
      });
      break;
    case 9:
      parsedBoilingPoint = $t(sharedMessages.valuesBetweenExclusiveExclusive, {
        minValue: bp.boiling_point_min,
        maxValue: bp.boiling_point_max,
        unit,
      });
      break;
    default:
      break;
  }

  return parsedBoilingPoint;
};
</script>
<style scoped>
.text-field-input-right >>> input {
  text-align: right;
}
</style>
