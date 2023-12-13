<template>
  <v-form
    class="flex-table-container"
    :value="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col cols="12">
          <v-autocomplete
            :disabled="!isEditing"
            :value="itemId"
            :rules="[required]"
            @input="updateItemId"
            label="物理化学的危険性 / Physical and Chemical Hazards"
            outlined
            :items="section2GHSItemList"
            data-cy="sds-table-section2-ghs__general__item"
          />
        </v-col>
      </v-row>
      <v-row>
        <v-col cols="12">
          <v-autocomplete
            :items="categoryList"
            :value="categoryId"
            @input="updateCategoryId"
            class="sds-input"
            label="区分"
            single-line
            outlined
            chips
            small-chips
            deletable-chips
            data-cy="sds-table-section2-ghs__general__classification"
          />
        </v-col>
      </v-row>
      <v-row v-if="hasHazard(itemId)">
        <v-col cols="12">
          <v-autocomplete
            :items="hazardList"
            :value="parseSection2HazardList"
            @change="updateHazard"
            class="sds-input"
            label="毒性情報"
            single-line
            outlined
            multiple
            chips
            deletable-chips
            data-cy="sds-table-section2-ghs__general__hazard"
          />
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { computed, onMounted, PropType, ref, onUpdated } from 'vue';

import {
  SdsSection2Hazard,
} from '@/interfaces/model/general/sds';
import {
  section2GHSCategoryList,
  section2GHSItemList,
  section2HazardList,
} from '@/lib/formItem';
import { required } from '@/lib/rule';
import { Section2GHSItemId } from '@/lib/enum';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  isValid: {
    type: Boolean,
    default: false,
  },
  itemId: {
    type: Number,
    required: true,
  },
  categoryId: {
    type: Number,
    required: true,
  },
  sdsSection2HazardList: {
    type: Array as PropType<Array<SdsSection2Hazard>>,
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:itemId', data: number): void;
  (e: 'update:categoryId', data: number): void;
  (e: 'update:sdsSection2HazardList', data: Array<SdsSection2Hazard>): void;
}>();

const form = ref<any | null>(null);

const categoryList = computed(() => {
  return section2GHSCategoryList.filter((x) => {
    return x.itemId == props.itemId || x.itemId == 0;
  });
});

const hazardList = computed(() => {
  return section2HazardList.filter((x) => {
    return x.itemId == props.itemId || x.itemId == 0;
  });
});

const parseSection2HazardList = computed((): Array<number> => {
  return props.sdsSection2HazardList.map((x) => x.hazard_id);
});

const hasHazard = (itemId: number): boolean => {
  return [
    Section2GHSItemId.REPRODUCTIVE_TOXICITY.value,
    Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE.value,
    Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE.value,
  ].includes(itemId);
};

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateItemId = (e: number) => {
  emits('update:itemId', e);
};

const updateCategoryId = (e: number) => {
  emits('update:categoryId', e);
};

const updateHazard = (e: Array<number>) => {
  const data: Array<SdsSection2Hazard> = [];

  e.forEach((hazardId: number): void => {
    data.push({
      id: 0,
      sds_id: '',
      sds_section2_id: 0,
      hazard_id: hazardId,
      created_at: DateTime.local().toISO(),
      updated_at: DateTime.local().toISO(),
      deleted_at: null,
    })
  })

  emits('update:sdsSection2HazardList', data);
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
