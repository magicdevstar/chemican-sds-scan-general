<template>
  <div class="">
    <div class="status-bar wrap-container d-flex align-center">
      <v-chip label class="status">
        <div v-if="plan === PlanId.FREE">
          <span class="accent-font">{{ plan.text }}</span
          >を利用中
        </div>
        <div v-else>
          <span class="accent-font">{{ role }}</span
          >権限で利用中
        </div>
      </v-chip>
      <v-spacer></v-spacer>
      <v-chip label class="status">
        登録SDS件数
        <span class="pl-3 accent-font">
          {{ total }}件（データ化完了 {{ done }}件） / {{ plan.maxUploadText }}
        </span>
      </v-chip>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue';
import { dispatchGetCompanySdsesCount } from '@/store/main/actionsMain';
import { PlanId, RoleId, StatusId } from '@/lib/enum';
import { store } from '@/store/index';
import {
  readCompany,
  readCompanyId,
  readUserProfile,
} from '@/store/main/getters';

const total = ref(0);
const done = ref(0);
const keywordList = ref<Array<string>>([]);
const uploadingToCompletedStatusIdList = ref<Array<number>>([
  ...StatusId.uploadingToCompletedValues(),
]);
const secondCheckDoneToCompletedStatusIdList = ref<Array<number>>([
  ...StatusId.secondCheckDoneToCompletedValues(),
]);

const role = computed(
  () => RoleId.fromRoleId(readUserProfile(store).role.id).text
);
const plan = computed((): PlanId => {
  return PlanId.fromPlanId(readCompany(store).plan_id);
});

const fetchCompanySdsesCountWithAll = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: readCompanyId(store),
    data: {
      keyword_list: keywordList.value,
      status_id_list: uploadingToCompletedStatusIdList.value,
    },
  });
  if (res) {
    total.value = res.data.total;
  }
};

const fetchCompanySdsesCountWithDone = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: readCompanyId(store),
    data: {
      keyword_list: keywordList.value,
      status_id_list: secondCheckDoneToCompletedStatusIdList.value,
    },
  });
  if (res) {
    done.value = res.data.total;
  }
};

onMounted(() => {
  fetchCompanySdsesCountWithAll();
  fetchCompanySdsesCountWithDone();
});
</script>
