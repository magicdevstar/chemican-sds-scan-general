<template>
  <div>
    <div v-if="step === 2" class="d-flex">
      <div class="select-area">
        <div class="mb-6">対象法令 / 細則を選択してください</div>
        <v-autocomplete
          v-model="lawRegulationIds"
          :rules="[requiredSelection]"
          :items="lawRegulationList"
          deletable-chips
          outlined
          dense
          label=""
          multiple
          placeholder="該当法令なし"
          clearable
        />
      </div>
      <div v-if="lawRegulationIds.length > 0" class="arrow-area">
        <svg
          width="12"
          height="24"
          viewBox="0 0 12 24"
          fill="none"
          xmlns="http://www.w3.org/2000/svg"
        >
          <path d="M0 24L12 12L0 0V24Z" fill="#0F8277" />
        </svg>
      </div>
      <div v-if="lawRegulationIds.length > 0" class="checkbox-area">
        <div class="mb-6">詳細条件を選択してください</div>
        <div>
          <v-checkbox
            v-if="includesShowSection3Cas(lawRegulationIds)"
            v-model="extractionTargets"
            value="section3Cas"
            multiple
            :label="extractionTargetText['section3Cas']"
            dense
            hide-details
          />
          <v-checkbox
            v-if="includesShowSection3Material(lawRegulationIds)"
            v-model="extractionTargets"
            value="section3Material"
            multiple
            :label="extractionTargetText['section3Material']"
            dense
            hide-details
          />
          <v-checkbox
            v-model="extractionTargets"
            value="section15"
            multiple
            :label="extractionTargetText['section15']"
            dense
            hide-details
          />
        </div>
      </div>
    </div>
    <div v-if="step === 3">
      <div class="input-area">
        <div class="mb-6">タイトルと概要を記入してください</div>
        <div>
          <div class="text-subtitle-1 black--text font-weight-bold">
            タイトル
          </div>
          <v-text-field
            v-model="title"
            :rules="[required]"
            outlined
            dense
            background-color="#F5F5F5"
            placeholder="タイトルを入力..."
          >
          </v-text-field>
        </div>
        <div>
          <div class="text-subtitle-1 black--text font-weight-bold">概要</div>
          <v-textarea
            v-model="description"
            :rules="[required]"
            outlined
            dense
            background-color="#F5F5F5"
            placeholder="概要を入力..."
          >
          </v-textarea>
        </div>
      </div>
    </div>
    <div v-if="step === 4">
      <div class="mb-6">
        「実行する」をクリックすると、以下の項目でチェックリストを作成します。
      </div>
      <div class="d-flex mb-6">
        <div class="law-regulation-area">
          <div class="text-subtitle-1 black--text font-weight-bold">
            対象法令 / 細則
          </div>
          <div class="law-regulation-list">
            <ul class="px-1">
              <li
                v-for="lawRegulationId in lawRegulationIds"
                :key="lawRegulationId"
              >
                {{ getLawRegulationText(lawRegulationId) }}
              </li>
            </ul>
          </div>
        </div>
        <div class="extraction-target-area">
          <div class="text-subtitle-1 black--text font-weight-bold">
            詳細条件
          </div>
          <div>
            <ul class="px-1">
              <li v-for="target in extractionTargets" :key="target">
                {{ extractionTargetText[target] }}
              </li>
            </ul>
          </div>
        </div>
      </div>
      <div class="mb-6">
        <div class="text-subtitle-1 black--text font-weight-bold">タイトル</div>
        <div>{{ title }}</div>
      </div>
      <div class="mb-6">
        <div class="text-subtitle-1 black--text font-weight-bold">概要</div>
        <div class="description">{{ description }}</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue';
import { required, requiredSelection } from '@/lib/rule';
import { useDynamicListComposable } from '@/views/composables/main/general/useDynamicList';

export type LawsAndRegulationsForm = {
  lawRegulationIds: string[];
  extractionTargets: ('section3Cas' | 'section3Material' | 'section15')[];
  title: string;
  description: string;
};

const props = defineProps<{
  step: number;
  form: LawsAndRegulationsForm;
}>();

const emit = defineEmits<{
  (e: 'update:form', form: LawsAndRegulationsForm): void;
}>();

const {
  lawRegulationList,
  getLawRegulationText,
  includesShowSection3Cas,
  includesShowSection3Material,
} = useDynamicListComposable();
const extractionTargetText = {
  section3Cas: '3章 CAS番号から抽出',
  section3Material: '3章 物質名称から抽出',
  section15: '15章 細則に該当するものを抽出',
} as const;

const lawRegulationIds = ref(props.form.lawRegulationIds);
const extractionTargets = ref(props.form.extractionTargets);
const title = ref(props.form.title);
const description = ref(props.form.description);

watch(
  () => props.form,
  (newForm) => {
    lawRegulationIds.value = newForm.lawRegulationIds;
    extractionTargets.value = newForm.extractionTargets;
    title.value = newForm.title;
    description.value = newForm.description;
  },
  { deep: true }
);

watch(lawRegulationIds, (newValue) => {
  // 法令の選択状態が変化したら表示しないチェックボックスの選択状態を解除する
  if (!includesShowSection3Cas(newValue)) {
    extractionTargets.value = extractionTargets.value.filter(
      (target) => target !== 'section3Cas'
    );
  }
  if (!includesShowSection3Material(newValue)) {
    extractionTargets.value = extractionTargets.value.filter(
      (target) => target !== 'section3Material'
    );
  }
  if (newValue.length === 0) {
    extractionTargets.value = [];
  }
  emit('update:form', {
    ...props.form,
    lawRegulationIds: newValue,
    extractionTargets: extractionTargets.value,
  });
});

watch([extractionTargets, title, description], () => {
  emit('update:form', {
    ...props.form,
    extractionTargets: extractionTargets.value,
    title: title.value,
    description: description.value,
  });
});
</script>

<style scoped lang="scss">
.select-area {
  width: 280px;
}
.arrow-area {
  margin-left: 20px;
  margin-right: 20px;
  svg {
    margin-top: 52px;
  }
}
.checkbox-area {
  .v-input--checkbox:first-child {
    margin-top: 0;
    padding-top: 0;
  }
}

.law-regulation-area,
.extraction-target-area {
  flex-basis: 50%;
}

.law-regulation-list {
  max-height: 130px;
  overflow-y: auto;
}

.description {
  max-height: 130px;
  overflow-y: auto;
  white-space: pre-wrap;
}
</style>
