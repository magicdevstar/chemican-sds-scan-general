<template>
  <div v-if="step === 2">
    <div>依頼内容をを記入してください</div>
    <div class="mb-6 red--text text--accent-2">※ケミカンへ依頼する場合、5営業日〜15営業日のお時間いただく場合がございます</div>
    <div class="mb-2 text-subtitle-1 black--text font-weight-bold">企業名：{{ company.name }} </div>
    <div>
      <div class="half-width">
        <v-autocomplete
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
      <div class="text-subtitle-1 black--text font-weight-bold">説明（作成したいリストの詳細を記載してください）</div>
      <div>
        <v-textarea
          v-model="form.description"
          :rules="[required]"
          outlined
          dense
          background-color="#F5F5F5"
          placeholder="説明を入力...">
        </v-textarea>
      </div>
    </div>
  </div>
  <div v-else-if="step === 3">
    <div class="mb-6">「実行する」をクリックすると、以下の項目でケミカンにチェクリストの依頼をします。</div>
    <div class="mb-6">
      <div class="text-subtitle-1 black--text font-weight-bold">会社名</div>
      <div class="description">{{ company.name }}</div>
    </div>
    <div class="mb-6">
      <div class="text-subtitle-1 black--text font-weight-bold">対象法令 / 細則</div>
      <div class="law-regulation-list">
        <ul class="px-1">
          <li v-for="lawRegulationId in form.lawRegulationIds" :key="lawRegulationId">
            {{ getLawRegulationText(lawRegulationId) }}
          </li>
        </ul>
      </div>
    </div>
    <div class="mb-6">
      <div class="text-subtitle-1 black--text font-weight-bold">説明</div>
      <div class="description">{{ form.description }}</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { Company } from '@/interfaces/vuex/company';
import { required } from '@/lib/rule';
import { useLawAndRegulationComposable } from '@/views/composables/main/general/useLawAndRegulation';

export type RequestsForm = {
  lawRegulationIds: string[];
  description: string;
};

defineProps<{
  company: Company;
  step: number;
  form: RequestsForm;
}>();

const { getLawRegulationText, lawRegulationList } = useLawAndRegulationComposable();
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
