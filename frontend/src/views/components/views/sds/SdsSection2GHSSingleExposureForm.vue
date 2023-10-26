<template>
  <v-form
    class="sds-table-section2"
    :value="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-row>
      <v-col>
        <v-combobox
          :readonly="!isEditing"
          :items="
            section2GhsSpecificTargetOrganToxicitySingleExposuresList
          "
          :value="toxicitiesValue(text)"
          @change="
            updateToxiciy(
              $event,
              hazardsValue(text),
            )
          "
          :rules="[hasNoNullText, required]"
          name="specificTargetOrganToxicitySingleExposures"
          label="特定標的臓器・全身毒性（単回曝露）"
          type="text"
          hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
          chips
        >
          <template v-slot:selection="comboboxActivator">
            <v-tooltip bottom>
              <template v-slot:activator="tooltipActivator">
                <v-chip
                  v-bind="{
                    ...comboboxActivator.attrs,
                    ...tooltipActivator.attrs,
                  }"
                  v-on="tooltipActivator.on"
                  :input-value="comboboxActivator.selected"
                  small
                  :readonly="!isEditing"
                >
                  <span>
                    {{ comboboxActivator.item }}
                  </span>
                </v-chip>
              </template>
              <span>{{ comboboxActivator.item }}</span>
            </v-tooltip>
          </template>
        </v-combobox>
      </v-col>
    </v-row>
    <v-row>
      <v-col>
        <v-combobox
          :readonly="!isEditing"
          :items="
            section2GhsSpecificTargetOrganToxicitySingleHazardsList
          "
          :value="hazardsValue(text)"
          @change="
            updateHazards(
              $event,
              toxicitiesValue(text),
            )
          "
          :rules="[hasNoNullTextArray, requiredSelection]"
          name="specificTargetOrganToxicityRepeatedExposureHazard"
          label="危険有害性情報(選択肢をクリックまたはキーボード入力後、Enterキーを押すと複数の値を入力できます)"
          type="text"
          hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
          chips
          multiple
          deletable-chips
        >
          <template v-slot:selection="comboboxActivator">
            <v-tooltip bottom>
              <template v-slot:activator="tooltipActivator">
                <v-chip
                  v-bind="{
                    ...comboboxActivator.attrs,
                    ...tooltipActivator.attrs,
                  }"
                  v-on="tooltipActivator.on"
                  :input-value="comboboxActivator.selected"
                  small
                  :close="isEditing"
                  :readonly="!isEditing"
                  @click:close="
                    comboboxActivator.parent.selectItem(
                      comboboxActivator.item
                    )
                  "
                >
                  <span>
                    {{ comboboxActivator.item }}
                  </span>
                </v-chip>
              </template>
              <span>{{ comboboxActivator.item }}</span>
            </v-tooltip>
          </template>
        </v-combobox>
      </v-col>
    </v-row>
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref, onUpdated } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import {
  section2GhsSpecificTargetOrganToxicitySingleExposuresList,
  section2GhsSpecificTargetOrganToxicitySingleHazardsList,
} from '@/lib/formItem';
import { required, requiredSelection, hasNoNullTextArray, hasNoNullText } from '@/lib/rule';

defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  isValid: {
    type: Boolean,
    default: false,
  },
  text: {
    type: String,
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:text', data: string): void;
}>();

const form = ref<any | null>(null);

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};
const toxicitiesValue = (value: string): string => {
  return value.split('(')[0];
};

const hazardsValue = (value: string): Array<string> => {
  const pattern = /\(.*\)/g;
  const result = value.match(pattern);
  if (!result) return [];

  // (xxxx|xxxx|xxxx)の最初と最後の()を削除して、|で分割
  const hazards = result[0].slice(1).slice(0, -1).split('|');
  if (!hazards.length || hazards[0] == '') return [];

  return hazards;
};

const updateToxiciy = (
  e: string | FormItem,
  hazardList: Array<string>,
) => {
  let data = '';
  let hazards = hazardList.length ? `(${hazardList.join('|')})` : '';

  if (typeof e === 'string') {
    data = `${e}${hazards}`;
  } else {
    data = `${e.value}${hazards}`;
  };

  emits('update:text', data);
};

const updateHazards = (
  e: Array<string | FormItem>,
  toxicity: string,
) => {
  let data = '';
  let hazards = '';
  if (e.length) {
    hazards = `(${e
      .map((v) => (typeof v === 'string' ? v : v.value))
      .join('|')})`;
  }
  data = `${toxicity}${hazards}`;

  emits('update:text', data);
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
