<template>
  <v-form ref="form" :value="isValid" @input="updateIsValid">
    <v-container class="px-5">
      <v-row>
        <v-col cols="12">
          <v-select
            :readonly="!isEditing"
            :value="applicable"
            :items="section15TypeList"
            label="Type"
            outlined
            class="sds-input"
            data-cy="sds__section15--new-applicable"
            @input="updateApplicable"
          />

          <v-autocomplete
            :items="lawList"
            :value="lawId"
            :rules="[required]"
            name="law"
            label="法令"
            hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            outlined
            :search-input.sync="searchLawValue"
            class="sds-input"
            data-cy="sds__section15--new-law"
            @input="updateLawId"
            @change="searchLawValue = ''"
          />

          <v-autocomplete
            :items="selectedLawRegulation1List"
            :value="regulation1Id"
            name="regulation1"
            label="規則1"
            hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            outlined
            clearable
            :search-input.sync="searchRegulation1Value"
            class="sds-input"
            data-cy="sds__section15--new-law"
            @input="updateRegulation1Id"
            @click:clear="updateRegulation1Id(RegulationId.DEFAULT.value)"
            @change="searchRegulation1Value = ''"
          />

          <v-autocomplete
            :items="selectedLawRegulation2List"
            :value="regulation2Id"
            name="regulation2"
            label="規則2"
            hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            outlined
            clearable
            :search-input.sync="searchRegulation2Value"
            class="sds-input"
            data-cy="sds__section15--new-law"
            @input="updateRegulation2Id"
            @click:clear="updateRegulation2Id(RegulationId.DEFAULT.value)"
            @change="searchRegulation2Value = ''"
          />

          <v-autocomplete
            :items="selectedLawRegulation3List"
            :value="regulation3Id"
            name="regulation3"
            label="規則3"
            hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            outlined
            clearable
            :search-input.sync="searchRegulation3Value"
            class="sds-input"
            data-cy="sds__section15--new-law"
            @input="updateRegulation3Id"
            @click:clear="updateRegulation3Id(RegulationId.DEFAULT.value)"
            @change="searchRegulation3Value = ''"
          />

          <v-autocomplete
            :items="selectedLawRegulation4List"
            :value="regulation4Id"
            name="regulation4"
            label="規則4"
            hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            outlined
            clearable
            :search-input.sync="searchRegulation4Value"
            class="sds-input"
            data-cy="sds__section15--new-law"
            @input="updateRegulation4Id"
            @click:clear="updateRegulation4Id(RegulationId.DEFAULT.value)"
            @change="searchRegulation4Value = ''"
          />
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue';

import {
  section15TypeList,
  lawList,
  regulation1List,
  regulation2List,
  regulation3List,
  regulation4List,
} from '@/lib/formItem';
import { required } from '@/lib/rule';
import { RegulationId } from '@/lib/enum';
import { VForm } from 'vuetify/lib/components';

const props = defineProps({
  isValid: {
    type: Boolean,
    required: true,
  },
  isEditing: {
    type: Boolean,
    required: true,
  },
  lawId: {
    type: Number,
    required: true,
  },
  applicable: {
    type: Boolean,
    required: true,
  },
  regulation1Id: {
    type: Number,
    required: true,
  },
  regulation2Id: {
    type: Number,
    required: true,
  },
  regulation3Id: {
    type: Number,
    required: true,
  },
  regulation4Id: {
    type: Number,
    required: true,
  },
  regulation5Id: {
    type: Number,
    required: true,
  },
});

const form = ref<InstanceType<typeof VForm> | null>(null);

const searchLawValue = ref<string>('');
const searchRegulation1Value = ref<string>('');
const searchRegulation2Value = ref<string>('');
const searchRegulation3Value = ref<string>('');
const searchRegulation4Value = ref<string>('');

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:applicable', data: boolean): void;
  (e: 'update:lawId', data: number): void;
  (e: 'update:regulation1Id', data: number): void;
  (e: 'update:regulation2Id', data: number): void;
  (e: 'update:regulation3Id', data: number): void;
  (e: 'update:regulation4Id', data: number): void;
  (e: 'update:regulation5Id', data: number): void;
}>();

const selectedLawRegulation1List = computed(() => {
  const list = [
    {
      value: RegulationId.DEFAULT.value,
      text: '',
    },
    ...regulation1List.filter((item) => {
      return item.lawId === props.lawId;
    }),
  ];

  return list;
});

const selectedLawRegulation2List = computed(() => {
  const list = [
    {
      value: RegulationId.DEFAULT.value,
      text: '',
    },
    ...regulation2List.filter((item) => {
      return item.lawId === props.lawId;
    }),
  ];

  return list;
});

const selectedLawRegulation3List = computed(() => {
  const list = [
    {
      value: RegulationId.DEFAULT.value,
      text: '',
    },
    ...regulation3List.filter((item) => {
      return item.lawId === props.lawId;
    }),
  ];

  return list;
});

const selectedLawRegulation4List = computed(() => {
  const list = [
    {
      value: RegulationId.DEFAULT.value,
      text: '',
    },
    ...regulation4List.filter((item) => {
      return item.lawId === props.lawId;
    }),
  ];

  return list;
});

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateApplicable = (e: boolean): void => {
  emits('update:applicable', e);
};

const updateLawId = (e: number): void => {
  emits('update:lawId', e);
};

const updateRegulation1Id = (e: number | null): void => {
  emits('update:regulation1Id', e ?? RegulationId.DEFAULT.value);
};

const updateRegulation2Id = (e: number | null): void => {
  emits('update:regulation2Id', e ?? RegulationId.DEFAULT.value);
};

const updateRegulation3Id = (e: number | null): void => {
  emits('update:regulation3Id', e ?? RegulationId.DEFAULT.value);
};

const updateRegulation4Id = (e: number | null): void => {
  emits('update:regulation4Id', e ?? RegulationId.DEFAULT.value);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
