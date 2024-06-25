<template>
  <v-dialog v-model="value" width="662" :retain-focus="false" @click:outside="closeDialog" @keydown.esc="closeDialog">
    <BaseFormCard :header="dialogTitle">
      <template v-slot:content>
        <v-card-text class="mt-4">
          <div class="content-mode">
            <v-form ref="formRef" v-model="isValidForm">
              <div v-if="current.mode === ''">
                <div class="mb-6">チェックリストの作成モードを選択してください</div>
                <div class="button-area">
                  <v-btn
                    class="flex-grow-1 custom-form-item"
                    outlined
                    @click="handleCreateByLawsAndRegulationsClick"
                  >
                    <v-icon left>mdi-plus</v-icon>
                    法令から作成する
                  </v-btn>
                  <v-btn
                    class="flex-grow-1 custom-form-item"
                    outlined
                    @click="handleCreateByMaterialsClick"
                    disabled
                  >
                    <v-icon left>mdi-plus</v-icon>
                    物質から作成する
                  </v-btn>
                </div>
                <div v-if="hasSubscription">
                  <button type="button" class="request-button" @click="handleCreateByRequestsClick">
                    対象法令がない、または細かい条件をケミカンに依頼する
                  </button>
                </div>
              </div>
              <div v-else-if="current.mode === 'byLawsAndRegulations'">
                <CreateByLawsAndRegulationsForm :form="form.byLawsAndRegulations" :step="current.step" />
              </div>
              <div v-else-if="current.mode === 'byMaterials'">
                <CreateByMaterialsForm />
              </div>
              <div v-else-if="current.mode === 'byRequests'">
                <CreateByRequestsForm :form="form.byRequests" :company="company" :step="current.step" />
              </div>
            </v-form>
          </div>
        </v-card-text>
        <v-divider></v-divider>
      </template>
      <template v-slot:action>
        <!-- 法令から作成 -->
        <template v-if="current.mode === 'byLawsAndRegulations'">
          <v-card-actions v-if="current.step === 2">
            <v-btn class="font-weight-bold" color="cancel" text @click="handlePrevStepClick" :loading="isLoading">戻る</v-btn>
            <v-spacer></v-spacer>
            <v-btn class="font-weight-bold" color="cancel" text @click="closeDialog" :loading="isLoading">キャンセル</v-btn>
            <v-btn
              class="font-weight-bold"
              color="primary"
              text
              :disabled="form.byLawsAndRegulations.extractionTargets.length === 0"
              @click="handleNextStepClick"
              :loading="isLoading"
            >
              次へ進む
            </v-btn>
          </v-card-actions>
          <v-card-actions v-else-if="current.step === 3">
            <v-btn class="font-weight-bold" color="cancel" text @click="handlePrevStepClick" :loading="isLoading">戻る</v-btn>
            <v-spacer></v-spacer>
            <v-btn class="font-weight-bold" color="cancel" text @click="closeDialog" :loading="isLoading">キャンセル</v-btn>
            <v-btn
              class="font-weight-bold"
              color="primary"
              text
              :disabled="form.byLawsAndRegulations.title === '' || form.byLawsAndRegulations.description === ''"
              @click="handleNextStepClick"
              :loading="isLoading"
            >
              作成する
            </v-btn>
          </v-card-actions>
          <v-card-actions v-else-if="current.step === 4">
            <v-btn class="font-weight-bold" color="cancel" text @click="handlePrevStepClick" :loading="isLoading">戻る</v-btn>
            <v-spacer></v-spacer>
            <v-btn class="font-weight-bold" color="cancel" text @click="closeDialog" :loading="isLoading">キャンセル</v-btn>
            <v-btn
              class="font-weight-bold"
              color="primary"
              text
              @click="handleSubmitByLawsAndRegulations"
              :loading="isLoading"
            >
              実行する
            </v-btn>
          </v-card-actions>
        </template>
        <!-- 依頼 -->
        <template v-else-if="current.mode === 'byRequests'">
          <v-card-actions v-if="current.step === 2">
            <v-btn class="font-weight-bold" color="cancel" text @click="handlePrevStepClick" :loading="isLoading">戻る</v-btn>
            <v-spacer></v-spacer>
            <v-btn class="font-weight-bold" color="cancel" text @click="closeDialog" :loading="isLoading">キャンセル</v-btn>
            <v-btn
              class="font-weight-bold"
              color="primary"
              text
              @click="handleNextStepClick"
              :disabled="form.byRequests.description === ''"
              :loading="isLoading"
            >
              ケミカンへ依頼を送信する
            </v-btn>
          </v-card-actions>
          <v-card-actions v-if="current.step === 3">
            <v-btn class="font-weight-bold" color="cancel" text @click="handlePrevStepClick" :loading="isLoading">戻る</v-btn>
            <v-spacer></v-spacer>
            <v-btn class="font-weight-bold" color="cancel" text @click="closeDialog" :loading="isLoading">キャンセル</v-btn>
            <v-btn class="font-weight-bold" color="primary" text @click="handleSubmitByRequests" :loading="isLoading">実行する</v-btn>
          </v-card-actions>
        </template>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue';
import CreateByLawsAndRegulationsForm, {
  LawsAndRegulationsForm
} from '@/views/components/views/dynamicList/CreateByLawsAndRegulationsForm.vue';
import CreateByMaterialsForm from '@/views/components/views/dynamicList/CreateByMaterialsForm.vue';
import CreateByRequestsForm, { RequestsForm } from '@/views/components/views/dynamicList/CreateByRequestsForm.vue';
import { Company } from '@/interfaces/vuex/company';
import { PlanId } from '@/lib/enum';
import { readCompany } from '@/store/main/getters';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import { store } from "@/store/index";
import { dispatchCreateDynamicList, dispatchRequestDynamicList } from '@/store/main/actionsMain';
import { useDynamicListComposable } from '@/views/composables/main/general/useDynamicList';

const props = defineProps<{
  value: boolean;
  company: Company;
}>();
const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'created'): void;
}>();
const model = computed({
  get: () => props.value,
  set: value => emit('input', value),
})

const current = ref<{
  mode: '' | 'byLawsAndRegulations' | 'byMaterials' | 'byRequests';
  step: number;
}>({
  mode: '',
  step: 1,
});
const form = ref<{
  byLawsAndRegulations: LawsAndRegulationsForm;
  byMaterials?: unknown;
  byRequests: RequestsForm;
}>({
  byLawsAndRegulations: {
    lawRegulationIds: [],
    extractionTargets: [],
    title: '',
    description: '',
  },
  byRequests: {
    lawRegulationIds: [],
    description: '',
  },
});

const isLoading = ref(false);
const isValidForm = ref(false);
const formRef = ref();

const {
  getLawText,
  getLawRegulationText,
  getRegulationText,
  showSection3MaterialTargets,
  showSection3CasTargets,
} = useDynamicListComposable();

const dialogTitle = computed(() => {
  if (current.value.mode === '') {
    return '作成モードの選択';
  }
  if (current.value.mode === 'byLawsAndRegulations') {
    if (current.value.step === 1) {
      return '法令から作成する';
    }
    if (current.value.step === 2) {
      return '対象法令 / 細則の選択'
    }
    if (current.value.step === 3) {
      return 'チェックリストを作成';
    }
    if (current.value.step === 4) {
      return 'チェックリスト内容の確認';
    }
  }

  if (current.value.mode === 'byMaterials') {
    return '物質から作成する';
  }
  if (current.value.mode === 'byRequests') {
    if (current.value.step === 2) {
      return 'ケミカンに依頼';
    }
    if (current.value.step === 3) {
      return '依頼内容の確認';
    }
  }
  return '';
});

const closeDialog = () => {
  model.value = false;
  current.value.mode = '';
  current.value.step = 1;
  resetForm();
};

const resetForm = (step = 1) => {
  if (step < 2) {
    form.value.byLawsAndRegulations.lawRegulationIds = [];
    form.value.byLawsAndRegulations.extractionTargets = [];
    form.value.byRequests.lawRegulationIds = [];
    form.value.byRequests.description = '';
  }
  if (step < 3) {
    form.value.byLawsAndRegulations.title = '';
    form.value.byLawsAndRegulations.description = '';
  }
};

const hasSubscription = computed((): boolean => {
  return readCompany(store)["plan_id"] > PlanId.FREE.value;
});

const handleCreateByLawsAndRegulationsClick = () => {
  current.value.mode = 'byLawsAndRegulations';
  current.value.step = 2;
};
const handleCreateByMaterialsClick = () => {
  current.value.mode = 'byMaterials';
  current.value.step = 2;
};
const handleCreateByRequestsClick = () => {
  current.value.mode = 'byRequests';
  current.value.step = 2;
};

const handlePrevStepClick = () => {
  current.value.step -= 1;
  if (current.value.step === 1) {
    current.value.mode = '';
  }
  resetForm(current.value.step);
};

const handleNextStepClick = () => {
  current.value.step += 1;
  if (current.value.mode === 'byLawsAndRegulations' && current.value.step === 3) {
    form.value.byLawsAndRegulations.description = generateLawsAndRegulationsDescription();
  }
};

const handleSubmitByLawsAndRegulations = async () => {
  isLoading.value = true;
  try {
    const { lawRegulationIds, extractionTargets, title, description } = form.value.byLawsAndRegulations;
    await dispatchCreateDynamicList(store, {
      lawRegulationIds, extractionTargets, title, description,
    });
    emit('created');
    closeDialog();
  } finally {
    isLoading.value = false;
  }
};

const handleSubmitByRequests = async () => {
  isLoading.value = true;
  try {
    const company = readCompany(store);
    const payload = {
      companyName: company.name,
      description: form.value.byRequests.description,
      law_regulation_text: form.value.byRequests.lawRegulationIds.map(lawRegulationId => `${getLawRegulationText(lawRegulationId)}(${lawRegulationId})`)
    };
    await dispatchRequestDynamicList(store, payload);
    closeDialog();
  } finally {
    isLoading.value = false;
  }
};

const generateLawsAndRegulationsDescription = () => {
  const { lawRegulationIds } = form.value.byLawsAndRegulations;
  const lawSet: Set<string> = new Set();
  const regulationSet: Set<string> = new Set();
  lawRegulationIds.forEach(lawRegulationId => {
    const [lawId, regulationId] = lawRegulationId.split('-');
    lawSet.add(lawId);
    regulationSet.add(regulationId);
  });

  const shortLaws = Array.from(lawSet).map(lawId => getLawText(lawId)).join('、');
  const longLaws = Array.from(lawSet).map(lawId => getLawText(lawId, false)).join('、');
  const shortRegulations = Array.from(regulationSet).map(regulationId => getRegulationText(regulationId)).join('、');

  const section3CasLaws = lawRegulationIds
    .filter(lawRegulationId => showSection3CasTargets.includes(lawRegulationId))
    .map(lawRegulationId => {
      const [lawId] = lawRegulationId.split('-');
      return getLawText(lawId);
    })
    .join('、');

  const section3MaterialLaws = lawRegulationIds
    .filter(lawRegulationId => showSection3MaterialTargets.includes(lawRegulationId))
    .map(lawRegulationId => {
      const [lawId] = lawRegulationId.split('-');
      return getLawText(lawId);
    })
    .join('、');

  return `
リスト概要：　${longLaws}の規制対象物質を含む可能性のあるSDS
該当法令：　${shortLaws}
対象規則：　${shortRegulations}
抽出条件：以下の①②③のいずれかに該当するSDSを抽出
①　SDS15章（適用法令）に、[毒劇法]（← ここを可変にする）に該当すると考えられる内容の記載があるSDS
②　SDS3章（組成及び成分情報）に、${section3CasLaws}対象物質に指定されている物質のCAS番号が記載されているSDS
③　SDS3章（組成及び成分情報）に、${section3MaterialLaws}対象物質に指定されている対象物質名と完全に同じ物質名が記載されているSDS
注意事項：　抽出条件②について、CAS番号が指定されていない対象物質は抽出しておりません。抽出条件③について、SDS3章（組成及び成分情報）に、対象物質名と一部だけ同じというものは抽出しておりません。
出典：　NITE-CHRIP（ https://www.nite.go.jp/chem/chrip/chrip_search/sltLst ）
 `.trim();
}
</script>

<style scoped lang="scss">
.content-mode {
  display: flex;
  flex-direction: column;
  justify-content: space-between;

  .button-area {
    display: flex;
    gap: 24px;
    margin-bottom: 92px;
  }

  .request-button {
    color: $color-primary;
    text-decoration: underline;
    font-size: 12px;
    line-height: 20px;
    letter-spacing: 0.048px;
  }
}

</style>
