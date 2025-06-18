<template>
  <v-dialog
    :value="dialogValue"
    width="662"
    :retain-focus="false"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <BaseFormCard :header="dialogTitle">
      <template #content>
        <v-card-text class="mt-4">
          <div class="content-mode">
            <v-form ref="formRef" v-model="isValidForm">
              <div v-if="current.mode === ''">
                <div class="mb-6">
                  {{ $t(m.selectMode) }}
                </div>
                <div class="button-area">
                  <v-btn
                    :disabled="
                      !hasPermission(P.CHECK_LIST_REQUEST) || !hasSubscription
                    "
                    class="flex-grow-1 custom-form-item primary--text"
                    outlined
                    @click="handleCreateByLawsAndRegulationsClick"
                  >
                    <v-icon left>mdi-plus</v-icon>
                    {{ $t(sharedMessages.createFromLaws) }}
                  </v-btn>
                  <v-btn
                    class="flex-grow-1 custom-form-item"
                    outlined
                    disabled
                    @click="handleCreateByMaterialsClick"
                  >
                    <v-icon left>mdi-plus</v-icon>
                    {{ $t(sharedMessages.createFromMaterials) }}
                  </v-btn>
                </div>
                <div v-if="hasSubscription" class="request-area">
                  <button
                    type="button"
                    class="request-button"
                    @click="handleCreateByRequestsClick"
                  >
                    {{ $t(m.requestChemican) }}
                  </button>
                </div>
                <div v-else class="red--text mt-8">
                  <p>
                    {{ $t(m.paidPlanInfo) }}
                  </p>
                  <p class="mb-0">
                    {{ $t(m.upgradeInfo)
                    }}<a href="https://chemican.com/contact" target="_blank">{{
                      $t(m.here)
                    }}</a>
                  </p>
                </div>
              </div>
              <div v-else-if="current.mode === 'byLawsAndRegulations'">
                <CreateByLawsAndRegulationsForm
                  :form="form.byLawsAndRegulations"
                  :step="current.step"
                  @update:form="updateByLawsAndRegulationsForm"
                />
              </div>
              <div v-else-if="current.mode === 'byMaterials'">
                <CreateByMaterialsForm />
              </div>
              <div v-else-if="current.mode === 'byRequests'">
                <CreateByRequestsForm
                  :form="form.byRequests"
                  :company="company"
                  :step="current.step"
                  @update:form="updateByRequestsForm"
                />
              </div>
            </v-form>
          </div>
        </v-card-text>
        <v-divider></v-divider>
      </template>
      <template #action>
        <!-- 法令から作成 -->
        <template v-if="current.mode === 'byLawsAndRegulations'">
          <v-card-actions v-if="current.step === 2">
            <v-btn
              class="font-weight-bold"
              color="cancel"
              text
              :loading="isLoading"
              @click="handlePrevStepClick"
              >{{ $t(sharedMessages.back) }}</v-btn
            >
            <v-spacer></v-spacer>
            <v-btn
              class="font-weight-bold"
              color="cancel"
              text
              :loading="isLoading"
              @click="closeDialog"
              >{{ $t(sharedMessages.cancel) }}</v-btn
            >
            <v-btn
              class="font-weight-bold"
              color="primary"
              text
              :disabled="
                form.byLawsAndRegulations.extractionTargets.length === 0
              "
              :loading="isLoading"
              @click="handleNextStepClick"
            >
              {{ $t(m.next) }}
            </v-btn>
          </v-card-actions>
          <v-card-actions v-else-if="current.step === 3">
            <v-btn
              class="font-weight-bold"
              color="cancel"
              text
              :loading="isLoading"
              @click="handlePrevStepClick"
              >{{ $t(sharedMessages.back) }}</v-btn
            >
            <v-spacer></v-spacer>
            <v-btn
              class="font-weight-bold"
              color="cancel"
              text
              :loading="isLoading"
              @click="closeDialog"
              >{{ $t(sharedMessages.cancel) }}</v-btn
            >
            <v-btn
              class="font-weight-bold"
              color="primary"
              text
              :disabled="
                form.byLawsAndRegulations.title === '' ||
                form.byLawsAndRegulations.description === ''
              "
              :loading="isLoading"
              @click="handleNextStepClick"
            >
              {{ $t(sharedMessages.create) }}
            </v-btn>
          </v-card-actions>
          <v-card-actions v-else-if="current.step === 4">
            <v-btn
              class="font-weight-bold"
              color="cancel"
              text
              :loading="isLoading"
              @click="handlePrevStepClick"
              >{{ $t(sharedMessages.back) }}</v-btn
            >
            <v-spacer></v-spacer>
            <v-btn
              class="font-weight-bold"
              color="cancel"
              text
              :loading="isLoading"
              @click="closeDialog"
              >{{ $t(sharedMessages.cancel) }}</v-btn
            >
            <v-btn
              class="font-weight-bold"
              color="primary"
              text
              :loading="isLoading"
              @click="handleSubmitByLawsAndRegulations"
            >
              {{ $t(sharedMessages.execute) }}
            </v-btn>
          </v-card-actions>
        </template>
        <!-- 依頼 -->
        <template v-else-if="current.mode === 'byRequests'">
          <v-card-actions v-if="current.step === 2">
            <v-btn
              class="font-weight-bold"
              color="cancel"
              text
              :loading="isLoading"
              @click="handlePrevStepClick"
              >{{ $t(sharedMessages.back) }}</v-btn
            >
            <v-spacer></v-spacer>
            <v-btn
              class="font-weight-bold"
              color="cancel"
              text
              :loading="isLoading"
              @click="closeDialog"
              >{{ $t(sharedMessages.cancel) }}</v-btn
            >
            <v-btn
              class="font-weight-bold"
              color="primary"
              text
              :disabled="form.byRequests.description === ''"
              :loading="isLoading"
              @click="handleNextStepClick"
            >
              {{ $t(m.sendToChemican) }}
            </v-btn>
          </v-card-actions>
          <v-card-actions v-if="current.step === 3">
            <v-btn
              class="font-weight-bold"
              color="cancel"
              text
              :loading="isLoading"
              @click="handlePrevStepClick"
              >{{ $t(sharedMessages.back) }}</v-btn
            >
            <v-spacer></v-spacer>
            <v-btn
              class="font-weight-bold"
              color="cancel"
              text
              :loading="isLoading"
              @click="closeDialog"
              >{{ $t(sharedMessages.cancel) }}</v-btn
            >
            <v-btn
              class="font-weight-bold"
              color="primary"
              text
              :loading="isLoading"
              @click="handleSubmitByRequests"
              >{{ $t(sharedMessages.execute) }}</v-btn
            >
          </v-card-actions>
        </template>
      </template>
    </BaseFormCard>
  </v-dialog>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue';
import CreateByLawsAndRegulationsForm, {
  LawsAndRegulationsForm,
} from '@/views/pages/dynamicList/CreateByLawsAndRegulationsForm.vue';
import CreateByMaterialsForm from '@/views/pages/dynamicList/CreateByMaterialsForm.vue';
import CreateByRequestsForm, {
  RequestsForm,
} from '@/views/pages/dynamicList/CreateByRequestsForm.vue';
import { Company } from '@/interfaces/vuex/company';
import { PlanId } from '@/lib/enum';
import { readAssertedCompany } from '@/store/main/getters';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { store } from '@/store/index';
import {
  dispatchCreateDynamicList,
  dispatchRequestDynamicList,
} from '@/store/main/actionsMain';
import { useDynamicListComposable } from '@/composables/useDynamicList';
import { usePermissionComposable } from '@/composables/usePermission';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  selectMode: 'チェックリストの作成モードを選択してください',
  requestChemican: '対象法令がない、または細かい条件をケミカンに依頼する',
  paidPlanInfo:
    '※有料プランでは、チェックリストの基本的なルールはお客様ご自身で作成いただけます。さらに、複雑で詳細なカスタマイズが必要な場合は、ご依頼いただくことが可能です。',
  upgradeInfo: '※有料プランへのアップグレードは',
  here: 'こちら',
  next: '次へ進む',
  sendToChemican: 'ケミカンへ依頼を送信する',
  selectLawsAndRegulations: '対象法令 / 細則の選択',
  createChecklist: 'チェックリストを作成',
  confirmChecklist: 'チェックリスト内容の確認',
  requestToChemican: 'ケミカンに依頼',
  confirmRequest: '依頼内容の確認',
  containsRequlatedBy: '{shortLaws}の規制対象物質を含む可能性のあるSDS',
  listSummary: '{longLaws}の規制対象物質を含む可能性のあるSDS',
  applicableLaws: '該当法令： {fullLaws}',
  targetRegulations: '対象規則： {shortRegulations}',
  extractionConditionSingle: '抽出条件：以下に該当するSDSを抽出',
  extractionConditionMultiple: '抽出条件：以下いずれかに該当するSDSを抽出',
  conditionSection15:
    '{index}. SDS15章（適用法令）に、{shortLaws}に該当すると考えられる内容の記載があるSDS',
  conditionSection3Cas:
    '{index}. SDS3章（組成及び成分情報）に、{shortLaws}対象物質に指定されている物質のCAS番号が記載されているSDS',
  conditionSection3Material:
    '{index}. SDS3章（組成及び成分情報）に、{shortLaws}対象物質に指定されている対象物質名と完全に同じ物質名が記載されているSDS',
  notes: '注意事項：',
  source:
    '出典： NITE-CHRIP（ https://www.nite.go.jp/chem/chrip/chrip_search/sltLst ）',
  comma: '、',
});

const props = defineProps<{
  value: boolean;
  company: Company;
}>();
const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'created'): void;
}>();
const dialogValue = computed({
  get: () => props.value,
  set: (value) => emit('input', value),
});

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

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

const { getLawText, getLawRegulationText, getRegulationText } =
  useDynamicListComposable();

const dialogTitle = computed(() => {
  if (current.value.mode === '') {
    return $t(m.selectMode);
  }
  if (current.value.mode === 'byLawsAndRegulations') {
    if (current.value.step === 1) {
      return $t(sharedMessages.createFromLaws);
    }
    if (current.value.step === 2) {
      return $t(m.selectLawsAndRegulations);
    }
    if (current.value.step === 3) {
      return $t(m.createChecklist);
    }
    if (current.value.step === 4) {
      return $t(m.confirmChecklist);
    }
  }

  if (current.value.mode === 'byMaterials') {
    return $t(sharedMessages.createFromMaterials);
  }
  if (current.value.mode === 'byRequests') {
    if (current.value.step === 2) {
      return $t(m.requestToChemican);
    }
    if (current.value.step === 3) {
      return $t(m.confirmRequest);
    }
  }
  return '';
});

const closeDialog = () => {
  dialogValue.value = false;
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

const updateByRequestsForm = (updatedForm: Partial<RequestsForm>) => {
  if (updatedForm.lawRegulationIds !== undefined) {
    form.value.byRequests.lawRegulationIds = updatedForm.lawRegulationIds;
  }
  if (updatedForm.description !== undefined) {
    form.value.byRequests.description = updatedForm.description;
  }
};

const updateByLawsAndRegulationsForm = (
  updatedForm: LawsAndRegulationsForm
) => {
  form.value.byLawsAndRegulations = updatedForm;
};

const hasSubscription = computed((): boolean => {
  return readAssertedCompany(store)['plan_id'] > PlanId.FREE.value;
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
  if (
    current.value.mode === 'byLawsAndRegulations' &&
    current.value.step === 3
  ) {
    form.value.byLawsAndRegulations.title = generateLawsAndRegulationsTitle();
    form.value.byLawsAndRegulations.description =
      generateLawsAndRegulationsDescription();
  }
};

const handleSubmitByLawsAndRegulations = async () => {
  isLoading.value = true;
  try {
    const {
      lawRegulationIds,
      extractionTargets,
      title,
      description,
      dbt_types,
      law_ids,
      regulation_ids,
    } = form.value.byLawsAndRegulations;
    await dispatchCreateDynamicList(store, {
      lawRegulationIds,
      extractionTargets,
      title,
      description,
      dbt_types,
      law_ids,
      regulation_ids,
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
    const company = readAssertedCompany(store);
    const payload = {
      companyName: company.name,
      description: form.value.byRequests.description,
      law_regulation_text: form.value.byRequests.lawRegulationIds.map(
        (lawRegulationId) =>
          `${getLawRegulationText(lawRegulationId)}(${lawRegulationId})`
      ),
    };
    await dispatchRequestDynamicList(store, payload);
    emit('created');
    closeDialog();
  } finally {
    isLoading.value = false;
  }
};

const generateLawsAndRegulationsTitle = () => {
  const { lawRegulationIds } = form.value.byLawsAndRegulations;
  const shortLaws = lawRegulationIds
    .map((lawRegulationId) => {
      const lawId = lawRegulationId.split('-')[0];
      return getLawText(lawId, 'short');
    })
    .join($t(m.comma));
  return $t(m.containsRequlatedBy, { shortLaws: shortLaws.trim() });
};

const generateLawsAndRegulationsDescription = () => {
  const { lawRegulationIds, extractionTargets } =
    form.value.byLawsAndRegulations;
  const lawSet: Set<string> = new Set();
  const regulationSet: Set<string> = new Set();
  const comma = $t(m.comma);

  lawRegulationIds.forEach((lawRegulationId) => {
    const [lawId, regulationId] = lawRegulationId.split('-');
    lawSet.add(lawId);
    if (regulationId !== 'all') {
      regulationSet.add(regulationId);
    }
  });

  const shortLaws = Array.from(lawSet)
    .map((lawId) => getLawText(lawId, 'short'))
    .join(comma);
  const longLaws = Array.from(lawSet)
    .map((lawId) => getLawText(lawId, 'long'))
    .join(comma);
  const fullLaws = Array.from(lawSet)
    .map((lawId) => getLawText(lawId, 'full'))
    .join(comma);
  const shortRegulations = Array.from(regulationSet)
    .map((regulationId) => getRegulationText(regulationId))
    .join(comma);

  let extractionConditions: string[] = [];
  let conditionIndex = 1;

  if (extractionTargets.includes('section15')) {
    extractionConditions.push(
      $t(m.conditionSection15, { index: conditionIndex, shortLaws })
    );
    conditionIndex++;
  }
  if (extractionTargets.includes('section3Cas')) {
    extractionConditions.push(
      $t(m.conditionSection3Cas, { index: conditionIndex, shortLaws })
    );
    conditionIndex++;
  }
  if (extractionTargets.includes('section3Material')) {
    extractionConditions.push(
      $t(m.conditionSection3Material, { index: conditionIndex, shortLaws })
    );
    conditionIndex++;
  }

  return `
${$t(m.listSummary, { longLaws })}
${$t(m.applicableLaws, { fullLaws })}
${$t(m.targetRegulations, { shortRegulations })}
${$t(
  extractionConditions.length > 1
    ? m.extractionConditionMultiple
    : m.extractionConditionSingle
)}
${extractionConditions.join('\n')}
${$t(m.notes)}
${$t(m.source)}
 `.trim();
};
</script>

<style scoped lang="scss">
.content-mode {
  display: flex;
  flex-direction: column;
  justify-content: space-between;

  .button-area {
    display: flex;
    gap: 24px;
  }

  .request-area {
    margin-top: 92px;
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
