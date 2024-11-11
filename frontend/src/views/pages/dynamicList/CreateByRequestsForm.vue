<template>
  <div v-if="step === 2">
    <div>{{ $t(m.enterRequestDetails) }}</div>
    <div class="mb-6 red--text text--accent-2">
      {{ $t(m.requestWarning) }}
    </div>
    <div class="mb-2 black--text font-weight-bold font-size-12">
      {{ $t(sharedMessages.companyName) }}：{{ company.name }}
    </div>
    <div>
      <div class="half-width">
        <v-autocomplete
          v-model="lawRegulationIds"
          :items="lawRegulationList"
          deletable-chips
          outlined
          dense
          label=""
          multiple
          :placeholder="$t(sharedMessages.noLawRegulation)"
          clearable
        />
      </div>
      <div class="black--text font-weight-bold font-size-12">
        {{ $t(m.descriptionLabel) }}
      </div>
      <div>
        <v-textarea
          v-model="description"
          :rules="[required]"
          outlined
          dense
          background-color="#F5F5F5"
          :placeholder="$t(m.enterDescription)"
          @input="emit('update:form', { description })"
        >
        </v-textarea>
      </div>
    </div>
  </div>
  <div v-else-if="step === 3">
    <div class="mb-6">
      {{ $t(m.clickToRequestChecklist) }}
    </div>
    <div class="mb-6">
      <div class="black--text font-weight-bold font-weight-12">
        {{ $t(sharedMessages.companyName) }}
      </div>
      <div class="description">{{ company.name }}</div>
    </div>
    <div class="mb-6">
      <div class="black--text font-weight-bold font-weight-12">
        {{ $t(sharedMessages.targetLawRegulation) }}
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
    <div class="mb-6">
      <div class="black--text font-weight-bold font-weight-12">
        {{ $t(m.descriptionLabel) }}
      </div>
      <div class="description">{{ description }}</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue';
import { Company } from '@/interfaces/vuex/company';
import { required } from '@/lib/rule';
import { useDynamicListComposable } from '@/composables/useDynamicList';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  enterRequestDetails: '依頼内容を記入してください',
  requestWarning:
    '※ケミカンへ依頼する場合、5営業日〜15営業日のお時間いただく場合がございます',
  descriptionLabel: '説明（作成したいリストの詳細を記載してください）',
  enterDescription: '説明を入力...',
  clickToRequestChecklist:
    '「実行する」をクリックすると、以下の項目でケミカンにチェクリストの依頼をします。',
});

export type RequestsForm = {
  lawRegulationIds: string[];
  description: string;
};

const props = defineProps<{
  company: Company;
  step: number;
  form: RequestsForm;
}>();

const emit = defineEmits<{
  (e: 'update:form', form: RequestsForm): void;
}>();

const {
  getLawText,
  getRegulationText,
  getLawRegulationText,
  lawRegulationList,
} = useDynamicListComposable();

const lawRegulationIds = ref(props.form.lawRegulationIds);
const description = ref(props.form.description);

watch(lawRegulationIds, (newValue) => {
  if (newValue.length === 0) {
    description.value = '';
    emit('update:form', { lawRegulationIds: newValue, description: '' });
  } else {
    const newDescription = generateRequestsDescription(newValue);
    description.value = newDescription;
    emit('update:form', {
      lawRegulationIds: newValue,
      description: newDescription,
    });
  }
});

const generateRequestsDescription = (newLawRegulationIds: string[]) => {
  console.log('newLawRegulationIds', newLawRegulationIds);
  const lawSet: Set<string> = new Set();
  const regulationSet: Set<string> = new Set();
  newLawRegulationIds.forEach((lawRegulationId) => {
    const [lawId, regulationId] = lawRegulationId.split('-');
    lawSet.add(lawId);
    regulationId !== 'all' ? regulationSet.add(regulationId) : null;
  });

  const longLaws = Array.from(lawSet)
    .map((lawId) => getLawText(lawId, 'long'))
    .join('、');
  const fullLaws = Array.from(lawSet)
    .map((lawId) => getLawText(lawId, 'full'))
    .join('、');
  const shortRegulations = Array.from(regulationSet)
    .map((regulationId) => getRegulationText(regulationId))
    .join('、');
  return `
リスト概要： ${longLaws}の規制対象物質を含む可能性のあるSDS

該当法令： ${fullLaws}
対象規則： ${shortRegulations}
抽出条件：
注意事項：
出典：
 `.trim();
};
</script>

<style scoped lang="scss">
.half-width {
  width: 50%;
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
