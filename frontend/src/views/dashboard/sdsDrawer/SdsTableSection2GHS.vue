<template>
  <div>
    <v-data-table
      :headers="headerSection2"
      :items="sdsSection2List"
      :items-per-page="sdsSection2List.length"
      hide-default-footer
      :no-data-text="$t(sharedMessages.noDataText)"
      data-cy="sds_table_section2_admin_section2_data-table"
      class="primary-bg"
    >
      <template #header.action>
        <v-menu v-if="isEditing" min-width="400">
          <template #activator="menuActivator">
            <v-tooltip bottom>
              <template #activator="tooltipActivator">
                <v-btn
                  x-small
                  fab
                  outlined
                  depressed
                  color="primary"
                  v-bind="{ ...tooltipActivator.attrs, ...menuActivator.attrs }"
                  v-on="{ ...tooltipActivator.on, ...menuActivator.on }"
                >
                  <v-icon>mdi-menu</v-icon>
                </v-btn>
              </template>
              <span>{{ $t(m.bulkEditMenu) }}</span>
            </v-tooltip>
          </template>

          <v-list subheader>
            <v-list-item-group color="primary">
              <v-subheader class="text-right">
                {{ $t(m.physicochemicalHazard) }}
                <v-divider inset />
              </v-subheader>
              <v-list-item>
                <v-list-item-title
                  @click="addGHSPhysicochemicalHazardAsNonClassified"
                >
                  {{ $t(m.nonClassified) }}
                </v-list-item-title>
              </v-list-item>
              <v-list-item>
                <v-list-item-title @click="addGHSPhysicochemicalHazardAsHyphen">
                  {{ $t(m.returnToHyphen) }}
                </v-list-item-title>
              </v-list-item>
              <v-subheader class="text-right">
                {{ $t(m.healthHazard) }}
                <v-divider inset />
              </v-subheader>
              <v-list-item>
                <v-list-item-title @click="addGHSHealthHazardAsNonClassified">
                  {{ $t(m.nonClassified) }}
                </v-list-item-title>
              </v-list-item>
              <v-list-item>
                <v-list-item-title @click="addGHSHealthHazardAsHyphen">
                  {{ $t(m.returnToHyphen) }}
                </v-list-item-title>
              </v-list-item>
              <v-subheader class="text-right">
                {{ $t(m.environmentalHazard) }}
                <v-divider inset />
              </v-subheader>
              <v-list-item>
                <v-list-item-title
                  @click="addGHSEnvironmentalHazardAsNonClassified"
                >
                  {{ $t(m.nonClassified) }}
                </v-list-item-title>
              </v-list-item>
              <v-list-item>
                <v-list-item-title @click="addGHSEnvironmentalHazardAsHyphen">
                  {{ $t(m.returnToHyphen) }}
                </v-list-item-title>
              </v-list-item>
              <v-subheader class="text-right">
                {{ $t(m.allItems) }}
                <v-divider inset />
              </v-subheader>
              <v-list-item>
                <v-list-item-title @click="addGHSAsNonClassified">
                  {{ $t(m.nonClassified) }}
                </v-list-item-title>
              </v-list-item>
              <v-list-item>
                <v-list-item-title @click="addGHSAsHyphen">
                  {{ $t(m.returnToHyphen) }}
                </v-list-item-title>
              </v-list-item>
            </v-list-item-group>
          </v-list>
        </v-menu>
      </template>
      <template #item.itemId="{ item }">
        <div
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ parseSection2Item(item) }}
        </div>
      </template>
      <template #item.categoryId="{ item }">
        <div
          :style="{ textDecoration: item.deleted_at ? 'line-through' : 'none' }"
        >
          {{ parseSection2Category(item) }}
        </div>
      </template>
      <template #item.hazardId="{ item }">
        <div
          v-for="(hazard, index) in item.sds_section2_hazard_list"
          :key="index"
          :style="{
            textDecoration: hazard.deleted_at ? 'line-through' : 'none',
          }"
        >
          {{ parseSection2Hazard(hazard) }}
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
            section2Index = index;
            openEditSection2Modal();
            bindSection2(index);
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
          color="error"
          outlined
          @click="
            section2Index = index;
            openDeleteSection2Modal();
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
          color="primary"
          @click="
            section2Index = index;
            openRescueSection2Modal();
          "
        >
          <v-icon>mdi-delete-clock-outline</v-icon>
        </v-btn>
      </template>
      <template v-if="isEditing" #foot>
        <tr>
          <td colspan="7">
            <v-btn
              block
              outlined
              color="primary"
              width="100%"
              @click="openAddSection2Modal"
            >
              <v-icon> mdi-plus </v-icon
              >{{ $t(sharedMessages.addComponentInfo) }}
            </v-btn>
          </td>
        </tr>
      </template>
    </v-data-table>
    <v-dialog
      v-if="isEditing && deleteSection2Modal"
      v-model="deleteSection2Modal"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{
            $t(sharedMessages.subjectDeleteConfirmation, {
              subject: parseSection2Item(sdsSection2List[section2Index]),
            })
          }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(sharedMessages.deleteWarning) }}<br />
          <p>{{ $t(sharedMessages.dataToDelete) }}</p>
          {{ $t(m.item) }}:{{
            parseSection2Item(sdsSection2List[section2Index])
          }}
          <br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteSection2();
              closeDeleteSection2Modal();
            "
          >
            {{ $t(sharedMessages.delete) }}
          </v-btn>
          <v-spacer />
          <v-btn color="cancel" text @click="closeDeleteSection2Modal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && rescueSection2Modal"
      v-model="rescueSection2Modal"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ parseSection2Item(sdsSection2List[section2Index])
          }}{{ $t(m.cancelDeleteFlag) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(m.cancelDeleteFlagWarning) }}<br />
          <p>{{ $t(m.dataToCancelDeleteFlag) }}</p>
          {{ $t(m.item) }}:{{
            parseSection2Item(sdsSection2List[section2Index])
          }}
          <br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueSection2Modal">
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer />
          <v-btn
            color="primary"
            text
            @click="
              rescueSection2();
              closeRescueSection2Modal();
            "
          >
            {{ $t(m.cancelDeleteFlag) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && editSection2Modal"
      v-model="editSection2Modal"
      width="800"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.editPrompt) }}
        </v-card-title>

        <v-divider></v-divider>
        <SdsSection2Form
          :is-editing="isEditing"
          :is-valid.sync="isValidUpdatedSection2"
          :category-id.sync="updatedSection2.category_id"
          :item-id.sync="updatedSection2.item_id"
          :sds-section2-hazard-list.sync="
            updatedSection2.sds_section2_hazard_list
          "
        />

        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="
              closeEditSection2Modal();
              clearForm();
            "
          >
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer />
          <v-btn
            color="primary"
            text
            :disabled="!isValidUpdatedSection2"
            @click="
              updateSection2();
              clearForm();
              closeEditSection2Modal();
            "
          >
            {{ $t(sharedMessages.update) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && addSection2Modal"
      v-model="addSection2Modal"
      width="800"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.addSummaryInfo) }}
        </v-card-title>

        <v-divider></v-divider>
        <SdsSection2Form
          :is-editing="isEditing"
          :is-valid.sync="isValid"
          :category-id.sync="newSection2.category_id"
          :item-id.sync="newSection2.item_id"
          :sds-section2-hazard-list.sync="newSection2.sds_section2_hazard_list"
        />
        <v-container>
          <v-row>
            <v-col aria-controls="2" class="add-button-position"> </v-col>
          </v-row>
        </v-container>
        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="
              closeAddSection2Modal();
              clearForm();
            "
          >
            {{ $t(sharedMessages.back) }}
          </v-btn>
          <v-spacer />
          <v-btn
            :disabled="!isValid"
            text
            color="primary"
            data-cy="sds-table-section2-ghs__admin__add-button"
            @click="
              addSection2();
              closeAddSection2Modal();
              clearForm();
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
import { onMounted, PropType, ref, reactive, onUpdated, computed } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { SdsSection2, SdsSection2Hazard } from '@/interfaces/model/general/sds';
import { NewSdsSection2 } from '@/lib/constructor/model/general/sds';
import {
  Section2GHSItemId,
  Section2GHSCategoryId,
  Section2GHSHazardId,
} from '@/lib/enum';
import SdsSection2Form from '@/views/dashboard/sdsDrawer/forms/SdsSection2Form.vue';
import { VForm } from 'vuetify/lib/components';
import { readUserLocale } from '@/store/main/getters';
import { store } from '@/store/index';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);
const locale = computed(() => readUserLocale(store));
const textProperty = locale.value === 'ja-JP' ? 'text' : 'textEn';

const m = defineMessages({
  bulkEditMenu: '一括編集メニュー',
  physicochemicalHazard: '物理化学的危険性',
  nonClassified: '区分外にする',
  returnToHyphen: 'ハイフンに戻す',
  healthHazard: '健康に対する有害性',
  environmentalHazard: '環境に対する有害性',
  allItems: '全ての項目',
  item: '項目',
  toxicity: '毒性',
  cancelDeleteFlag: 'の削除フラグを取り消しますか',
  cancelDeleteFlagWarning:
    '「削除フラグを取り消す」をクリックすると、データの削除フラグが取り消されます。',
  dataToCancelDeleteFlag: '削除フラグを取り消しするデータ',
});

const props = defineProps({
  sdsSection2List: {
    type: Array as PropType<Array<SdsSection2>>,
    required: true,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});
const isValid = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:sdsSection2List', data: Array<SdsSection2>): void;
}>();

const form = ref<InstanceType<typeof VForm> | null>(null);
const headerSection2 = [
  { text: $t(m.item), value: 'itemId', sortable: false },
  { text: $t(sharedMessages.category), value: 'categoryId', sortable: false },
  { text: $t(m.toxicity), value: 'hazardId', sortable: false },
  { text: '', value: 'action', sortable: false },
];

const addSection2Modal = ref<boolean>(false);
const editSection2Modal = ref<boolean>(false);
const rescueSection2Modal = ref<boolean>(false);
const deleteSection2Modal = ref<boolean>(false);
const section2Index = ref<number>(0);
const newSection2 = reactive<SdsSection2>(structuredClone(NewSdsSection2));
const updatedSection2 = reactive<SdsSection2>(structuredClone(NewSdsSection2));
const isValidUpdatedSection2 = ref<boolean>(false);

const addSection2 = (): void => {
  const data = structuredClone(props.sdsSection2List);
  props.sdsSection2List.some((section2: SdsSection2, index: number) => {
    if (section2.item_id == newSection2.item_id) {
      if (
        [
          Section2GHSCategoryId.DEFAULT.value,
          Section2GHSCategoryId.NOT_CATEGORIZABLE.value,
        ].includes(section2.category_id)
      ) {
        data[index].category_id = newSection2.category_id;
        data[index].sds_section2_hazard_list =
          newSection2.sds_section2_hazard_list;
      } else {
        data.push(structuredClone(newSection2));
      }

      return true;
    }
  });

  data.sort((a, b) => {
    return a.item_id - b.item_id;
  });

  emits('update:sdsSection2List', structuredClone(data));
};

const parseSection2Item = (section2: SdsSection2): string => {
  return Section2GHSItemId.fromId(section2.item_id)[textProperty];
};

const parseSection2Category = (section2: SdsSection2): string => {
  return Section2GHSCategoryId.fromId(section2.category_id)[textProperty];
};

const parseSection2Hazard = (hazard: SdsSection2Hazard): string => {
  return Section2GHSHazardId.fromId(hazard.hazard_id)[textProperty];
};

const openAddSection2Modal = (): void => {
  addSection2Modal.value = true;
};

const closeAddSection2Modal = (): void => {
  addSection2Modal.value = false;
};

const openEditSection2Modal = (): void => {
  editSection2Modal.value = true;
};

const closeEditSection2Modal = (): void => {
  editSection2Modal.value = false;
};

const openRescueSection2Modal = (): void => {
  rescueSection2Modal.value = true;
};

const closeRescueSection2Modal = (): void => {
  rescueSection2Modal.value = false;
};

const openDeleteSection2Modal = (): void => {
  deleteSection2Modal.value = true;
};

const closeDeleteSection2Modal = (): void => {
  deleteSection2Modal.value = false;
};

const bindSection2 = (index: number): void => {
  section2Index.value = index;

  updatedSection2.id = props.sdsSection2List[index].id;
  updatedSection2.sds_id = props.sdsSection2List[index].sds_id;
  updatedSection2.item_id = props.sdsSection2List[index].item_id;
  updatedSection2.category_id = props.sdsSection2List[index].category_id;
  updatedSection2.sds_section2_hazard_list = structuredClone(
    props.sdsSection2List[index].sds_section2_hazard_list
  );
  updatedSection2.created_at = props.sdsSection2List[index].created_at;
  updatedSection2.updated_at = props.sdsSection2List[index].updated_at;
  updatedSection2.deleted_at = props.sdsSection2List[index].deleted_at;
};

const updateSection2 = (): void => {
  const data = props.sdsSection2List;
  data[section2Index.value].item_id = updatedSection2.item_id;
  data[section2Index.value].category_id = updatedSection2.category_id;
  data[section2Index.value].sds_section2_hazard_list =
    updatedSection2.sds_section2_hazard_list;

  emits('update:sdsSection2List', structuredClone(data));
};

const rescueSection2 = (): void => {
  const data = props.sdsSection2List;
  data[section2Index.value].deleted_at = null;

  emits('update:sdsSection2List', structuredClone(data));
};

const deleteSection2 = (): void => {
  const data = props.sdsSection2List;
  data[section2Index.value].deleted_at = now().toISO();

  emits('update:sdsSection2List', structuredClone(data));
};

const clearForm = (): void => {
  newSection2.item_id = 0;
  newSection2.category_id = Section2GHSCategoryId.DEFAULT.value;
  newSection2.sds_section2_hazard_list = [];
};

const addGHSAsHyphen = (): void => {
  const data = props.sdsSection2List;
  for (const section2 of data) {
    section2.category_id = Section2GHSCategoryId.DEFAULT.value;
    for (const hazard of section2.sds_section2_hazard_list) {
      hazard.deleted_at = now().toISO();
    }
  }

  emits('update:sdsSection2List', structuredClone(data));
};

const addGHSAsNonClassified = (): void => {
  const data = props.sdsSection2List;
  for (const section2 of data) {
    section2.category_id = Section2GHSCategoryId.NOT_CATEGORIZABLE.value;
    for (const hazard of section2.sds_section2_hazard_list) {
      hazard.deleted_at = now().toISO();
    }
  }

  emits('update:sdsSection2List', structuredClone(data));
};

const addGHSPhysicochemicalHazardAsNonClassified = (): void => {
  const section2List = structuredClone(props.sdsSection2List);
  section2List.forEach((section2: SdsSection2) => {
    if (
      section2.item_id == Section2GHSItemId.EXPLOSIVES.value ||
      section2.item_id == Section2GHSItemId.FLAMMABLE_GASES.value ||
      section2.item_id == Section2GHSItemId.AEROSOLS.value ||
      section2.item_id == Section2GHSItemId.OXIDIZING_GASES.value ||
      section2.item_id == Section2GHSItemId.GASES_UNDER_PRESSURE.value ||
      section2.item_id == Section2GHSItemId.FLAMMABLE_LIQUIDS.value ||
      section2.item_id == Section2GHSItemId.FLAMMABLE_SOLIDS.value ||
      section2.item_id ==
        Section2GHSItemId.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES.value ||
      section2.item_id == Section2GHSItemId.PYROPHORIC_LIQUIDS.value ||
      section2.item_id == Section2GHSItemId.PYROPHORIC_SOLIDS.value ||
      section2.item_id ==
        Section2GHSItemId.SELF_HEATING_SUBSTANCES_AND_MIXTURES.value ||
      section2.item_id == Section2GHSItemId.SUBSTANCES_AND_MIXTURES.value ||
      section2.item_id == Section2GHSItemId.OXIDIZING_LIQUIDS.value ||
      section2.item_id == Section2GHSItemId.OXIDIZING_SOLIDS.value ||
      section2.item_id == Section2GHSItemId.ORGANIC_PEROXIDES.value ||
      section2.item_id == Section2GHSItemId.CORROSIVE_TO_METALS.value ||
      section2.item_id == Section2GHSItemId.DESENSITIZED_EXPLOSIVES.value
    ) {
      section2.category_id = Section2GHSCategoryId.NOT_CATEGORIZABLE.value;
      section2.sds_section2_hazard_list.forEach((hazard: SdsSection2Hazard) => {
        hazard.hazard_id = Section2GHSHazardId.DEFAULT.value;
      });
    }
  });

  emits('update:sdsSection2List', section2List);
};

const addGHSHealthHazardAsNonClassified = (): void => {
  const section2List = structuredClone(props.sdsSection2List);
  section2List.forEach((section2: SdsSection2) => {
    if (
      section2.item_id == Section2GHSItemId.ACUTE_TOXICITY_ORAL.value ||
      section2.item_id == Section2GHSItemId.ACUTE_TOXICITY_DERMAL.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_GASES.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_VAPOURS.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_DUSTS.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_MISTS.value ||
      section2.item_id == Section2GHSItemId.SKIN_CORROSION_IRRITATION.value ||
      section2.item_id == Section2GHSItemId.SERIOUS_EYE_DAMAGE.value ||
      section2.item_id == Section2GHSItemId.RESPIRATORY_SENSITIZATION.value ||
      section2.item_id == Section2GHSItemId.SKIN_SENSITIZATION.value ||
      section2.item_id == Section2GHSItemId.GERM_CELL_MUTAGENICITY.value ||
      section2.item_id == Section2GHSItemId.CARCINOGENICITY.value ||
      section2.item_id == Section2GHSItemId.REPRODUCTIVE_TOXICITY.value ||
      section2.item_id ==
        Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE
          .value ||
      section2.item_id ==
        Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE
          .value ||
      section2.item_id == Section2GHSItemId.ASPIRATION_HAZARD.value
    ) {
      section2.category_id = Section2GHSCategoryId.NOT_CATEGORIZABLE.value;
      section2.sds_section2_hazard_list.forEach((hazard: SdsSection2Hazard) => {
        hazard.hazard_id = Section2GHSHazardId.DEFAULT.value;
      });
    }
  });

  emits('update:sdsSection2List', section2List);
};

const addGHSEnvironmentalHazardAsNonClassified = (): void => {
  const section2List = structuredClone(props.sdsSection2List);
  section2List.forEach((section2: SdsSection2) => {
    if (
      section2.item_id ==
        Section2GHSItemId.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE.value ||
      section2.item_id ==
        Section2GHSItemId.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM
          .value ||
      section2.item_id == Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER.value
    ) {
      section2.category_id = Section2GHSCategoryId.NOT_CATEGORIZABLE.value;
      section2.sds_section2_hazard_list.forEach((hazard: SdsSection2Hazard) => {
        hazard.hazard_id = Section2GHSHazardId.DEFAULT.value;
      });
    }
  });

  emits('update:sdsSection2List', section2List);
};

const addGHSPhysicochemicalHazardAsHyphen = (): void => {
  const section2List = structuredClone(props.sdsSection2List);
  section2List.forEach((section2: SdsSection2) => {
    if (
      section2.item_id == Section2GHSItemId.ACUTE_TOXICITY_ORAL.value ||
      section2.item_id == Section2GHSItemId.ACUTE_TOXICITY_DERMAL.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_GASES.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_VAPOURS.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_DUSTS.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_MISTS.value ||
      section2.item_id == Section2GHSItemId.SKIN_CORROSION_IRRITATION.value ||
      section2.item_id == Section2GHSItemId.SERIOUS_EYE_DAMAGE.value ||
      section2.item_id == Section2GHSItemId.RESPIRATORY_SENSITIZATION.value ||
      section2.item_id == Section2GHSItemId.SKIN_SENSITIZATION.value ||
      section2.item_id == Section2GHSItemId.GERM_CELL_MUTAGENICITY.value ||
      section2.item_id == Section2GHSItemId.CARCINOGENICITY.value ||
      section2.item_id == Section2GHSItemId.REPRODUCTIVE_TOXICITY.value ||
      section2.item_id ==
        Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE
          .value ||
      section2.item_id ==
        Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE
          .value ||
      section2.item_id == Section2GHSItemId.ASPIRATION_HAZARD.value
    ) {
      section2.category_id = Section2GHSCategoryId.DEFAULT.value;
      section2.sds_section2_hazard_list.forEach((hazard: SdsSection2Hazard) => {
        hazard.hazard_id = Section2GHSHazardId.DEFAULT.value;
      });
    }
  });

  emits('update:sdsSection2List', section2List);
};

const addGHSHealthHazardAsHyphen = (): void => {
  const section2List = structuredClone(props.sdsSection2List);
  section2List.forEach((section2: SdsSection2) => {
    if (
      section2.item_id == Section2GHSItemId.ACUTE_TOXICITY_ORAL.value ||
      section2.item_id == Section2GHSItemId.ACUTE_TOXICITY_DERMAL.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_GASES.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_VAPOURS.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_DUSTS.value ||
      section2.item_id ==
        Section2GHSItemId.ACUTE_TOXICITY_INHALATION_MISTS.value ||
      section2.item_id == Section2GHSItemId.SKIN_CORROSION_IRRITATION.value ||
      section2.item_id == Section2GHSItemId.SERIOUS_EYE_DAMAGE.value ||
      section2.item_id == Section2GHSItemId.RESPIRATORY_SENSITIZATION.value ||
      section2.item_id == Section2GHSItemId.SKIN_SENSITIZATION.value ||
      section2.item_id == Section2GHSItemId.GERM_CELL_MUTAGENICITY.value ||
      section2.item_id == Section2GHSItemId.CARCINOGENICITY.value ||
      section2.item_id == Section2GHSItemId.REPRODUCTIVE_TOXICITY.value ||
      section2.item_id ==
        Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE
          .value ||
      section2.item_id ==
        Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE
          .value ||
      section2.item_id == Section2GHSItemId.ASPIRATION_HAZARD.value
    ) {
      section2.category_id = Section2GHSCategoryId.DEFAULT.value;
      section2.sds_section2_hazard_list.forEach((hazard: SdsSection2Hazard) => {
        hazard.hazard_id = Section2GHSHazardId.DEFAULT.value;
      });
    }
  });

  emits('update:sdsSection2List', section2List);
};

const addGHSEnvironmentalHazardAsHyphen = (): void => {
  const section2List = structuredClone(props.sdsSection2List);
  section2List.forEach((section2: SdsSection2) => {
    if (
      section2.item_id ==
        Section2GHSItemId.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE.value ||
      section2.item_id ==
        Section2GHSItemId.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM
          .value ||
      section2.item_id == Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER.value
    ) {
      section2.category_id = Section2GHSCategoryId.DEFAULT.value;
      section2.sds_section2_hazard_list.forEach((hazard: SdsSection2Hazard) => {
        hazard.hazard_id = Section2GHSHazardId.DEFAULT.value;
      });
    }
  });

  emits('update:sdsSection2List', section2List);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});

onUpdated((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
