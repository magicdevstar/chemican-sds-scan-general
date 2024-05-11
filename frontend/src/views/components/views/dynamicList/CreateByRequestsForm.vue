<template>
  <div>
    <div>依頼内容をを記入してください</div>
    <div class="mb-6 red--text text--accent-2">※ケミカンへ依頼する場合、5営業日〜15営業日のお時間いただく場合がございます</div>
    <div class="mb-2 text-subtitle-1 black--text font-weight-bold">企業名：{{ company.name }} </div>
    <div>
      <div class="half-width">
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
</template>

<script setup lang="ts">
import { Company } from '@/interfaces/vuex/company';
import { required, requiredSelection } from '@/lib/rule';
import store from '@/store';
import { readCompany } from '@/store/main/getters';
import { useLawAndRegulationComposable } from '@/views/composables/main/general/useLawAndRegulation';

export type RequestsForm = {
  lawRegulationIds: string[];
  description: string;
};

const props = defineProps<{
  company: Company;
  form: RequestsForm;
}>();

const company = readCompany(store);
const { lawRegulationList } = useLawAndRegulationComposable();
</script>

<style scoped lang="scss">
.half-width {
  width: 50%;
}
</style>
