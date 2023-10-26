<template>
	<div>
		<v-expansion-panels readonly multiple flat v-model="expanded">
			<v-expansion-panel>
				<v-expansion-panel-content class="pt-3 primary-bg">
					<v-data-table
						:headers="headerSection9"
						:items="boilingPointList"
						:items-per-page="boilingPointList.length"
						hide-default-footer
						no-data-text="データが登録されていません"
						data-cy="sds_table_section3_admin_section9_data-table"
						class="primary-bg"
					>
						<template v-slot:item.boilingPoint="{ item }">
							<div
								:style="{
									textDecoration: item.deleted_at ? 'line-through' : 'none',
								}"
							>
								{{ parseBoilingPoint(item) }}
							</div>
						</template>
						<template v-slot:item.boilingPointMeasurement="{ item }">
							<div
								:style="{
									textDecoration: item.deleted_at ? 'line-through' : 'none',
								}"
							>
								{{ item.measurement_method }}
							</div>
						</template>
						<template v-slot:item.action="{ item, index }" v-if="isEditing">
							<v-btn
								@click="
									boilingPointIndex = index;
									openEditBoilingPointModal();
									bindBoilingPoint();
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
									openDeleteBoilingPointModal();
									boilingPointIndex = index;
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
									boilingPointIndex = index;
									openRescueBoilingPointModal();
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
										@click="openNewBoilingPointModal"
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
    <v-dialog v-if="isEditing" v-model="modalDeleteBoilingPoint" width="500">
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
              deleteBoilingPoint();
              closeDeleteBoilingPointModal();
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteBoilingPointModal">
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalRescueBoilingPoint" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第9章のデータの削除フラグを外しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除フラグを外す」をクリックすると、データに付与された削除フラグが外されます。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueBoilingPointModal">
            戻る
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
            削除フラグを外す
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditBoilingPoint">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第9章のデータを編集してください
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
					<SdsSection9BoilingPointForm
						:isEditing="isEditing"
						:isValid.sync="isValidUpdatedBoilingPoint"
						:boilingPointUnit.sync="updatedBoilingPoint.boiling_point_unit"
						:boilingPointMin.sync="updatedBoilingPoint.boiling_point_min"
						:boilingPointMax.sync="updatedBoilingPoint.boiling_point_max"
						:boilingPointInequaritySignMin.sync="updatedBoilingPoint.boiling_point_inequarity_sign_min"
						:boilingPointInequaritySignMax.sync="updatedBoilingPoint.boiling_point_inequarity_sign_max"
						:measurementMethod.sync="updatedBoilingPoint.measurement_method"
						:boilingPointInequaritySign.sync="updatedBoilingPointInequaritySign"
					/>
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditBoilingPointModal">
            戻る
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
            変更する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalNewBoilingPoint">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          沸点のデータを登録してください
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
					<SdsSection9BoilingPointForm
						:isEditing="isEditing"
						:isValid.sync="isValidUpdatedBoilingPoint"
						:boilingPointUnit.sync="newBoilingPoint.boiling_point_unit"
						:boilingPointMin.sync="newBoilingPoint.boiling_point_min"
						:boilingPointMax.sync="newBoilingPoint.boiling_point_max"
						:boilingPointInequaritySignMin.sync="newBoilingPoint.boiling_point_inequarity_sign_min"
						:boilingPointInequaritySignMax.sync="newBoilingPoint.boiling_point_inequarity_sign_max"
						:measurementMethod.sync="newBoilingPoint.measurement_method"
						:boilingPointInequaritySign.sync="newBoilingPointInequaritySign"
					/>
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeNewBoilingPointModal">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            :disabled="!isValidUpdatedBoilingPoint"
            @click="
              addBoilingPoint();
              closeNewBoilingPointModal();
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
  SdsSection9BoilingPoint,
} from '@/interfaces/model/general/sds';
import { NewSdsSection9BoilingPoint } from '@/lib/constructor/model/general/sds';
import { formatInequality } from '@/lib/formatter';
import { TEMPERATURE_MINIMUM, TEMPERATURE_MAXIMUM } from '@/lib/constant';

import SdsSection9BoilingPointForm from '@/views/components/views/sds/SdsSection9BoilingPointForm.vue';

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
  { text: '沸点', value: 'boilingPoint', sortable: false },
  { text: '計測方法・測定方法・方法', value: 'boilingPointMeasurement', sortable: false },
  { text: '', value: 'action', sortable: false },
];
const isValidNewBoilingPoint = ref<boolean>(false);
const isValidUpdatedBoilingPoint = ref<boolean>(false);
const expanded = ref<Array<number>>([0]);

const newBoilingPoint = reactive<SdsSection9BoilingPoint>(structuredClone(NewSdsSection9BoilingPoint))
const updatedBoilingPoint = reactive<SdsSection9BoilingPoint>(structuredClone(NewSdsSection9BoilingPoint))
const newBoilingPointInequaritySign = ref<number>(0);
const updatedBoilingPointInequaritySign = ref<number>(0);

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
	updatedBoilingPoint.sds_id = props.boilingPointList[boilingPointIndex.value].sds_id;
	updatedBoilingPoint.sds_product_id = props.boilingPointList[boilingPointIndex.value].sds_product_id;
	updatedBoilingPoint.boiling_point = props.boilingPointList[boilingPointIndex.value].boiling_point;
	updatedBoilingPoint.boiling_point_min = props.boilingPointList[boilingPointIndex.value].boiling_point_min;
	updatedBoilingPoint.boiling_point_max = props.boilingPointList[boilingPointIndex.value].boiling_point_max;
	updatedBoilingPoint.boiling_point_inequarity_sign_min = props.boilingPointList[boilingPointIndex.value].boiling_point_inequarity_sign_min;
	updatedBoilingPoint.boiling_point_inequarity_sign_max = props.boilingPointList[boilingPointIndex.value].boiling_point_inequarity_sign_max;
	updatedBoilingPoint.boiling_point_unit = props.boilingPointList[boilingPointIndex.value].boiling_point_unit;
	updatedBoilingPoint.measurement_method = props.boilingPointList[boilingPointIndex.value].measurement_method;
	if (updatedBoilingPoint.boiling_point_min == updatedBoilingPoint.boiling_point_max) {
		updatedBoilingPointInequaritySign.value = 1;
	} else if (updatedBoilingPoint.boiling_point_max == TEMPERATURE_MAXIMUM) {
		switch (updatedBoilingPoint.boiling_point_inequarity_sign_min) {
			case '≧':
				updatedBoilingPointInequaritySign.value = 2;
				break;
			case '>':
				updatedBoilingPointInequaritySign.value = 3;
				break;
			default:
				updatedBoilingPointInequaritySign.value = 9;
				break;
		}
	} else if (updatedBoilingPoint.boiling_point_min == TEMPERATURE_MINIMUM) {
		switch (updatedBoilingPoint.boiling_point_inequarity_sign_max) {
			case '≦':
				updatedBoilingPointInequaritySign.value = 4;
				break;
			case '<':
				updatedBoilingPointInequaritySign.value = 5;
				break;
			default:
				updatedBoilingPointInequaritySign.value = 9;
				break;
		}
	} else {
		if (updatedBoilingPoint.boiling_point_inequarity_sign_min == '≧' && updatedBoilingPoint.boiling_point_inequarity_sign_max == '≦') {
			updatedBoilingPointInequaritySign.value = 6;
		} else if (updatedBoilingPoint.boiling_point_inequarity_sign_min == '≧' && updatedBoilingPoint.boiling_point_inequarity_sign_max == '<') {
			updatedBoilingPointInequaritySign.value = 7;
		} else if (updatedBoilingPoint.boiling_point_inequarity_sign_min == '>' && updatedBoilingPoint.boiling_point_inequarity_sign_max == '≦') {
			updatedBoilingPointInequaritySign.value = 8;
		} else if (updatedBoilingPoint.boiling_point_inequarity_sign_min == '>' && updatedBoilingPoint.boiling_point_inequarity_sign_max == '<') {
			updatedBoilingPointInequaritySign.value = 9;
		} else {
			updatedBoilingPointInequaritySign.value = 9;
		}
	}
};

const clearNewForm = () => {
  newBoilingPoint.boiling_point = '';
  newBoilingPoint.boiling_point_inequarity_sign_max = '';
  newBoilingPoint.boiling_point_inequarity_sign_min = '';
  newBoilingPoint.boiling_point_min = 0;
  newBoilingPoint.boiling_point_max = 0;
  newBoilingPoint.boiling_point_unit = '';
  newBoilingPoint.measurement_method = '';

  newBoilingPointInequaritySign.value = 1;
};

const addBoilingPoint = () => {
	switch (newBoilingPointInequaritySign.value) {
		case 1:
			newBoilingPoint.boiling_point_max = newBoilingPoint.boiling_point_min;
			newBoilingPoint.boiling_point_inequarity_sign_min = '=';
			newBoilingPoint.boiling_point_inequarity_sign_max = '=';
			break;
		case 2:
			newBoilingPoint.boiling_point_max = TEMPERATURE_MAXIMUM;
			newBoilingPoint.boiling_point_inequarity_sign_min = '≧';
			newBoilingPoint.boiling_point_inequarity_sign_max = '≦';
			break;
		case 3:
			newBoilingPoint.boiling_point_max = TEMPERATURE_MAXIMUM;
			newBoilingPoint.boiling_point_inequarity_sign_min = '>';
			newBoilingPoint.boiling_point_inequarity_sign_max = '≦';
			break;
		case 4:
			newBoilingPoint.boiling_point_min = TEMPERATURE_MINIMUM;
			newBoilingPoint.boiling_point_inequarity_sign_min = '≧';
			newBoilingPoint.boiling_point_inequarity_sign_max = '≦';
			break;
		case 5:
			newBoilingPoint.boiling_point_min = TEMPERATURE_MINIMUM;
			newBoilingPoint.boiling_point_inequarity_sign_min = '≧';
			newBoilingPoint.boiling_point_inequarity_sign_max = '<';
			break;
		case 6:
			newBoilingPoint.boiling_point_inequarity_sign_min = '≧';
			newBoilingPoint.boiling_point_inequarity_sign_max = '≦';
			break;
		case 7:
			newBoilingPoint.boiling_point_inequarity_sign_min = '≧';
			newBoilingPoint.boiling_point_inequarity_sign_max = '<';
			break;
		case 8:
			newBoilingPoint.boiling_point_inequarity_sign_min = '>';
			newBoilingPoint.boiling_point_inequarity_sign_max = '≦';
			break;
		case 9:
			newBoilingPoint.boiling_point_inequarity_sign_min = '>';
			newBoilingPoint.boiling_point_inequarity_sign_max = '<';
			break;
		default:
			break;
	}
  const data: Array<SdsSection9BoilingPoint> = [...props.boilingPointList];
  data.push(structuredClone(newBoilingPoint));

  emits('update:boilingPointList', data);
};

const editBoilingPoint = () => {
	switch (updatedBoilingPointInequaritySign.value) {
		case 1:
			updatedBoilingPoint.boiling_point_max = updatedBoilingPoint.boiling_point_min;
			updatedBoilingPoint.boiling_point_inequarity_sign_min = '=';
			updatedBoilingPoint.boiling_point_inequarity_sign_max = '=';
			break;
		case 2:
			updatedBoilingPoint.boiling_point_max = TEMPERATURE_MAXIMUM;
			updatedBoilingPoint.boiling_point_inequarity_sign_min = '≧';
			updatedBoilingPoint.boiling_point_inequarity_sign_max = '≦';
			break;
		case 3:
			updatedBoilingPoint.boiling_point_max = TEMPERATURE_MAXIMUM;
			updatedBoilingPoint.boiling_point_inequarity_sign_min = '>';
			updatedBoilingPoint.boiling_point_inequarity_sign_max = '≦';
			break;
		case 4:
			updatedBoilingPoint.boiling_point_min = TEMPERATURE_MINIMUM;
			updatedBoilingPoint.boiling_point_inequarity_sign_min = '≧';
			updatedBoilingPoint.boiling_point_inequarity_sign_max = '≦';
			break;
		case 5:
			updatedBoilingPoint.boiling_point_min = TEMPERATURE_MINIMUM;
			updatedBoilingPoint.boiling_point_inequarity_sign_min = '≧';
			updatedBoilingPoint.boiling_point_inequarity_sign_max = '<';
			break;
		case 6:
			updatedBoilingPoint.boiling_point_inequarity_sign_min = '≧';
			updatedBoilingPoint.boiling_point_inequarity_sign_max = '≦';
			break;
		case 7:
			updatedBoilingPoint.boiling_point_inequarity_sign_min = '≧';
			updatedBoilingPoint.boiling_point_inequarity_sign_max = '<';
			break;
		case 8:
			updatedBoilingPoint.boiling_point_inequarity_sign_min = '>';
			updatedBoilingPoint.boiling_point_inequarity_sign_max = '≦';
			break;
		case 9:
			updatedBoilingPoint.boiling_point_inequarity_sign_min = '>';
			updatedBoilingPoint.boiling_point_inequarity_sign_max = '<';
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
  data[boilingPointIndex.value].deleted_at = DateTime.utc().toString();

  emits('update:boilingPointList', data);
};

const rescueBoilingPoint = (): void => {
  const data: Array<SdsSection9BoilingPoint> = [...props.boilingPointList];
  data[boilingPointIndex.value].deleted_at = null;

  emits('update:boilingPointList', data);
};

const parseBoilingPoint = (fp: SdsSection9BoilingPoint):string => {
  let parsedBoilingPoint = '';
  if (fp.boiling_point_inequarity_sign_min == '=') {
    parsedBoilingPoint = `${fp.boiling_point_min}${fp.boiling_point_unit}${formatInequality(fp.boiling_point_inequarity_sign_min)}`;
  } else {
    if (fp.boiling_point_min != TEMPERATURE_MINIMUM) {
      parsedBoilingPoint += `${fp.boiling_point_min}${fp.boiling_point_unit}${formatInequality(fp.boiling_point_inequarity_sign_min)}`;
    }
    if (fp.boiling_point_max != TEMPERATURE_MAXIMUM) {
      parsedBoilingPoint += `${fp.boiling_point_max}${fp.boiling_point_unit}${formatInequality(fp.boiling_point_inequarity_sign_max)}`;
    }
  }
  return parsedBoilingPoint;
};

</script>
<style scoped>
.text-field-input-right >>> input {
  text-align: right;
}
</style>
