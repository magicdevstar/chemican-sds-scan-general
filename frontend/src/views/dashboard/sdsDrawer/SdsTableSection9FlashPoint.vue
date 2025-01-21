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
            :no-data-text="$t(sharedMessages.noDataText)"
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
    <v-dialog v-if="isEditing" v-model="modalDeleteFlashPoint" width="500">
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
              deleteFlashPoint();
              closeDeleteFlashPointModal();
            "
          >
            {{ $t(sharedMessages.delete) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteFlashPointModal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalRescueFlashPoint" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.removeDeleteFlagTitle) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(sharedMessages.rescueWarning) }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueFlashPointModal">
            {{ $t(sharedMessages.back) }}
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
            {{ $t(sharedMessages.removeDeleteFlag) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditFlashPoint">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editManufacturerData) }}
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
            {{ $t(sharedMessages.back) }}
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
            {{ $t(sharedMessages.change) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalNewFlashPoint">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(m.createFlashPoint) }}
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
            {{ $t(sharedMessages.back) }}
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
import { SdsSection9FlashPoint } from '@/interfaces/model/general/sds';
import { NewSdsSection9FlashPoint } from '@/lib/constructor/model/general/sds';
import { TEMPERATURE_MINIMUM, TEMPERATURE_MAXIMUM } from '@/lib/constant';
import SdsSection9FlashPointForm from '@/views/dashboard/sdsDrawer/forms/SdsSection9FlashPointForm.vue';
import { TemperatureUnitId } from '@/lib/enum';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  createFlashPoint: '引火点のデータを作成してください',
  flashPoint: '引火点',
});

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
  { text: $t(m.flashPoint), value: 'flashPoint', sortable: false },
  {
    text: $t(sharedMessages.measurementMethod),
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
  newFlashPoint.flash_point_inequality_sign = 1;
  newFlashPoint.flash_point_min = 0;
  newFlashPoint.flash_point_max = 0;
  newFlashPoint.unit_id = TemperatureUnitId.CELSIUS.value;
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
  data[flashPointIndex.value].deleted_at = now().toString();

  emits('update:flashPointList', data);
};

const rescueFlashPoint = (): void => {
  const data: Array<SdsSection9FlashPoint> = [...props.flashPointList];
  data[flashPointIndex.value].deleted_at = null;

  emits('update:flashPointList', data);
};

const parseFlashPoint = (fp: SdsSection9FlashPoint): string => {
  let parsedFlashPoint = '';
  const unit = TemperatureUnitId.fromId(fp.unit_id).text;

  switch (fp.flash_point_inequality_sign) {
    case 1:
      parsedFlashPoint = $t(sharedMessages.valuesEqual, {
        value: fp.flash_point_min,
        unit,
      });
      break;
    case 2:
      parsedFlashPoint = $t(sharedMessages.valuesGreaterThanOrEqual, {
        value: fp.flash_point_min,
        unit,
      });
      break;
    case 3:
      parsedFlashPoint = $t(sharedMessages.valuesGreaterThan, {
        value: fp.flash_point_min,
        unit,
      });
      break;
    case 4:
      parsedFlashPoint = $t(sharedMessages.valuesLessThanOrEqual, {
        value: fp.flash_point_max,
        unit,
      });
      break;
    case 5:
      parsedFlashPoint = $t(sharedMessages.valuesLessThan, {
        value: fp.flash_point_max,
        unit,
      });
      break;
    case 6:
      parsedFlashPoint = $t(sharedMessages.valuesBetweenInclusive, {
        minValue: fp.flash_point_min,
        maxValue: fp.flash_point_max,
        unit,
      });
      break;
    case 7:
      parsedFlashPoint = $t(sharedMessages.valuesBetweenExclusiveInclusive, {
        minValue: fp.flash_point_min,
        maxValue: fp.flash_point_max,
        unit,
      });
      break;
    case 8:
      parsedFlashPoint = $t(sharedMessages.valuesBetweenExclusive, {
        minValue: fp.flash_point_min,
        maxValue: fp.flash_point_max,
        unit,
      });
      break;
    case 9:
      parsedFlashPoint = $t(sharedMessages.valuesBetweenExclusiveExclusive, {
        minValue: fp.flash_point_min,
        maxValue: fp.flash_point_max,
        unit,
      });
      break;
    default:
      parsedFlashPoint = ''; // Handle invalid or missing condition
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
