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
              <div v-if="current.mode === 'byRequests'">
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
        <!-- 依頼 -->
        <template v-if="current.mode === 'byRequests'">
          <v-card-actions v-if="current.step === 2">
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
import CreateByRequestsForm, {
  RequestsForm,
} from '@/views/pages/dynamicList/CreateByRequestsForm.vue';
import { Company } from '@/interfaces/vuex/company';
import { readCompany } from '@/store/main/getters';
import BaseFormCard from '@/views/base/BaseFormCard.vue';
import { store } from '@/store/index';
import {
  dispatchRequestDynamicList,
} from '@/store/main/actionsMain';
import { useDynamicListComposable } from '@/composables/useDynamicList';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  requestChemican: '対象法令がない、または細かい条件をケミカンに依頼する',
  paidPlanInfo:
    '※有料プランでは、チェックリストの基本的なルールはお客様ご自身で作成いただけます。さらに、複雑で詳細なカスタマイズが必要な場合は、ご依頼いただくことが可能です。',
  upgradeInfo: '※有料プランへのアップグレードは',
  here: 'こちら',
  next: '次へ進む',
  sendToChemican: 'ケミカンへ依頼を送信する',
  requestToChemican: 'ケミカンに依頼',
  confirmRequest: '依頼内容の確認',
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

const current = ref<{
  mode: 'byRequests';
  step: number;
}>({
  mode: 'byRequests',
  step: 2,
});
const form = ref<{
  byRequests: RequestsForm;
}>({
  byRequests: {
    lawRegulationIds: [],
    description: '',
  },
});

const isLoading = ref(false);
const isValidForm = ref(false);
const formRef = ref();

const { getLawRegulationText } = useDynamicListComposable();

const dialogTitle = computed((): string => {
  if (current.value.step === 2) {
    return $t(m.requestToChemican) as string;
  }
  if (current.value.step === 3) {
    return $t(m.confirmRequest) as string;
  }
  return '';
});

const closeDialog = () => {
  dialogValue.value = false;
  current.value.step = 2;
  resetForm();
};

const resetForm = (step = 2) => {
  if (step < 2) {
    form.value.byRequests.lawRegulationIds = [];
    form.value.byRequests.description = '';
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

const handlePrevStepClick = () => {
  current.value.step -= 1;
  resetForm(current.value.step);
};

const handleNextStepClick = () => {
  current.value.step += 1;
};

const handleSubmitByRequests = async () => {
  isLoading.value = true;
  try {
    const company = readCompany(store);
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
</script>

<style scoped lang="scss">
.content-mode {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
</style>
