<template>
  <div>
    <div class="d-flex" v-if="step === 2">
      <div class="select-area">
        <div class="mb-6">対象法令 / 細則を選択してください</div>
        <v-autocomplete
          :rules="[requiredSelection]"
          :items="lawRegulationList"
          v-model="form.lawRegulationIds"
          deletable-chips
          outlined
          dense
          label=""
          multiple
          placeholder="該当法令なし"
          clearable
        />
      </div>
      <div class="arrow-area" v-if="form.lawRegulationIds.length > 0">
        <svg width="12" height="24" viewBox="0 0 12 24" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M0 24L12 12L0 0V24Z" fill="#0F8277"/>
        </svg>
      </div>
      <div class="checkbox-area" v-if="form.lawRegulationIds.length > 0">
        <div class="mb-6">詳細条件を選択してください</div>
        <div>
          <v-checkbox v-model="form.extractionTargets" value="section3Cas" multiple v-if="includesShowSection3Cas(form.lawRegulationIds)" :label="extractionTargetText['section3Cas']" dense hide-details />
          <v-checkbox v-model="form.extractionTargets" value="section3Material" multiple v-if="includesShowSection3Material(form.lawRegulationIds)" :label="extractionTargetText['section3Material']" dense hide-details />
          <v-checkbox v-model="form.extractionTargets" value="section15" multiple :label="extractionTargetText['section15']" dense hide-details />
        </div>
      </div>
    </div>
    <div v-if="step === 3">
      <div class="input-area">
        <div class="mb-6">タイトルと概要を記入してください</div>
        <div>
          <div class="text-subtitle-1 black--text font-weight-bold">タイトル</div>
          <v-text-field
            v-model="form.title"
            :rules="[required]"
            outlined
            dense
            background-color="#F5F5F5"
            placeholder="タイトルを入力...">
          </v-text-field>
        </div>
        <div>
          <div class="text-subtitle-1 black--text font-weight-bold">概要</div>
          <v-textarea
            v-model="form.description"
            :rules="[required]"
            outlined
            dense
            background-color="#F5F5F5"
            placeholder="概要を入力...">
          </v-textarea>
        </div>
      </div>
    </div>
    <div v-if="step === 4">
      <div class="mb-6">「実行する」をクリックすると、以下の項目でチェックリストを作成します。</div>
      <div class="d-flex mb-6">
        <div class="law-regulation-area">
          <div class="text-subtitle-1 black--text font-weight-bold">対象法令 / 細則</div>
          <div class="law-regulation-list">
            <ul class="px-1">
              <li v-for="lawRegulationId in form.lawRegulationIds" :key="lawRegulationId">
                {{ getLawRegulationText(lawRegulationId) }}
              </li>
            </ul>
          </div>
        </div>
        <div class="extraction-target-area">
          <div class="text-subtitle-1 black--text font-weight-bold">詳細条件</div>
          <div>
            <ul class="px-1">
              <li v-for="target in form.extractionTargets" :key="target">{{ extractionTargetText[target] }}</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="mb-6">
        <div class="text-subtitle-1 black--text font-weight-bold">タイトル</div>
        <div>{{ form.title }}</div>
      </div>
      <div class="mb-6">
        <div class="text-subtitle-1 black--text font-weight-bold">概要</div>
        <div class="description">{{ form.description }}</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { required, requiredSelection } from '@/lib/rule';
import { useLawAndRegulationComposable } from '@/views/composables/main/general/useLawAndRegulation';
import { watch } from 'vue';

export type LawsAndRegulationsForm = {
  lawRegulationIds: string[];
  extractionTargets: ('section3Cas' | 'section3Material' | 'section15')[];
  title: string;
  description: string;
};

const props = defineProps<{
  step: number;
  form: LawsAndRegulationsForm
}>();

watch(() => props.form.lawRegulationIds, (newValue) => {
  // 法令の選択状態が変化したら表示しないチェックボックスの選択状態を解除する
  if (!includesShowSection3Cas(newValue)) {
    props.form.extractionTargets = props.form.extractionTargets.filter((target) => target !== 'section3Cas');
  }
  if (!includesShowSection3Material(newValue)) {
    props.form.extractionTargets = props.form.extractionTargets.filter((target) => target !== 'section3Material');
  }
  if (newValue.length === 0) {
    props.form.extractionTargets = [];
  }
});

const { lawRegulationList, getLawRegulationText } = useLawAndRegulationComposable();
const extractionTargetText = {
  section3Cas: '3章 CAS番号から抽出',
  section3Material: '3章 物質名称から抽出',
  section15: '15章 細則に該当するものを抽出',
} as const;

const showSection3Cas = [
  '100000000-200000000', '100000000-200000001', '100000000-200000002', '100000000-200000003',
  '100010000-200010010', '100010000-200010011', '100020000-200020016', '100020000-200020004', '100020000-200020002',
  '100020000-200020003', '100020000-200020005', '100020000-200020006', '100020000-200020007', '100020000-200020008',
  '100020000-200020009', '100020000-200020010', '100020000-200020014', '100020000-200020025', '100020000-200020027',
  '100020000-200020028', '100030000-all', '100040000-all', '100020000-200020032', '100020000-200020037',
];
const showSection3Material = [
  '100000000-200000000', '100000000-200000001', '100000000-200000002', '100000000-200000003',
  '100010000-200010010', '100010000-200010011', '100020000-200020016', '100020000-200020004', '100020000-200020002',
  '100020000-200020003', '100020000-200020005', '100020000-200020006', '100020000-200020007', '100020000-200020008',
  '100020000-200020009', '100020000-200020010', '100020000-200020025', '100020000-200020027', '100020000-200020028',
  '100030000-all', '100040000-all', '100020000-200020032', '100020000-200020037',
];
const includesShowSection3Cas = (lawRegulationIds: string[]): boolean => {
  return lawRegulationIds.some((lawRegulationId) => showSection3Cas.includes(`${lawRegulationId}`));
};
const includesShowSection3Material = (lawRegulationIds: string[]): boolean => {
  return lawRegulationIds.some((lawRegulationId) => showSection3Material.includes(`${lawRegulationId}`));
};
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

.law-regulation-area, .extraction-target-area {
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
