<template>
  <v-form ref="form" :value="isValid" @input="updateIsValid">
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col>
          <v-select
            :readonly="!isEditing"
            :value="applicable"
            :items="section15TypeList"
            @input="updateApplicable"
            label="Type"
            outlined
            hide-details
          ></v-select>
        </v-col>
      </v-row>
      <v-row>
        <v-col>
          <v-autocomplete
            v-model="section15LawAndRegulation"
            :readonly="!isEditing"
            :items="section15List"
            item-value="tag"
            return-object
            name="law"
            label="法令"
            type="text"
            hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            outlined
            class="sds-input"
            data-cy="sds__section15--updated-law"
          ></v-autocomplete>
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import {
  onMounted,
  ref,
  computed,
} from 'vue';

import {
  section15TypeList,
  section15List,
} from '@/lib/formItem';

const props = defineProps({
  isValid: {
    type: Boolean,
    default: false,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
  applicable: {
    type: Boolean,
    required: true,
  },
  law: {
    type: String,
    required: true,
  },
  regulation1: {
    type: String,
    required: true,
  },
  regulation2: {
    type: String,
    required: true,
  },
  regulation3: {
    type: String,
    required: true,
  },
  regulation4: {
    type: String,
    required: true,
  },
  regulation5: {
    type: String,
    required: true,
  },
});

const form = ref<any | null>(null);


const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:applicable', data: boolean): void;
  (e: 'update:law', data: string): void;
  (e: 'update:regulation1', data: string): void;
  (e: 'update:regulation2', data: string): void;
  (e: 'update:regulation3', data: string): void;
  (e: 'update:regulation4', data: string): void;
  (e: 'update:regulation5', data: string): void;
}>();

const section15LawAndRegulation = computed({
  get(): Object {
    console.log(props.law);
    let data = { tag: '', text: '', value: ''};
    let tag = '';
    tag = `${props.law}`;
    if (props.regulation1 != '') {
      tag += `_${props.regulation1}`;
      if (props.regulation2 != '') {
        tag += `_${props.regulation2}`;
      }
    }
    data = section15List.find((e) => e.tag == tag) ?? { tag: '', text: '', value: ''};
    return data;
  },
  set(e: Object): void {
    let law = props.law;
    let regulation1 = props.regulation1;
    let regulation2 = props.regulation2;
    let regulation3 = props.regulation3;
    let regulation4 = props.regulation4;
    let regulation5 = props.regulation5;

    law = e.value;
    if (e?.children?.length) {
      regulation1 = e.children[0].value;
      if (e?.children[0]?.children?.length) {
        regulation2 = e.children[0].children[0].value;
      } else {
        regulation2 = '';
        regulation3 = '';
        regulation4 = '';
        regulation5 = '';
      }
    } else {
      regulation1 = '';
      regulation2 = '';
      regulation3 = '';
      regulation4 = '';
      regulation5 = '';
    }
    emits('update:law', law);
    emits('update:regulation1', regulation1);
    emits('update:regulation2', regulation2);
    emits('update:regulation3', regulation3);
    emits('update:regulation4', regulation4);
    emits('update:regulation5', regulation5);
  },
});

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateLaw = (e: string): void => {
  emits('update:law', e);
};

const updateApplicable = (e: boolean): void => {
  emits('update:applicable', e);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
