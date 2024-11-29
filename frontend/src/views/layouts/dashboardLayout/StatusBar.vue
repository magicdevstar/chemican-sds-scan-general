<template>
  <div class="">
    <div class="status-bar wrap-container d-flex align-center">
      <v-chip label class="status">
        <div v-if="plan === PlanId.FREE">
          <i18n :path="m.using">
            <span class="accent-font">{{ sharedMessages.freePlan }}</span>
          </i18n>
        </div>
        <div v-else>
          <i18n :path="m.roleActive">
            <span class="accent-font">{{ $t(role) }}</span>
          </i18n>
        </div>
      </v-chip>
      <v-spacer></v-spacer>
      <v-chip label class="status">
        {{ $t(m.registeredSdsCount) }}
        <span class="pl-3 accent-font">
          {{
            $t(m.registrationSummary, {
              registered: $n(total),
              completed: $n(done),
              max:
                plan.maxUpload === Infinity
                  ? $t(sharedMessages.unlimited)
                  : $n(plan.maxUpload),
            })
          }}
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
import { readUserProfile } from '@/store/main/getters';
import { defineMessages } from '@/lib/i18n';
import { sharedMessages } from '@/lib/shared-messages';

const m = defineMessages({
  using: '{0}を利用中',
  roleActive: '権限で利用中{0}',
  registeredSdsCount: '登録SDS件数',
  dataCompleted: 'データ化完了',
  registrationSummary:
    '{registered}件（データ化完了: {completed}件） / {max}件',
});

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
  () => RoleId.fromRoleId(readUserProfile(store).role.id).messageId
);
const plan = computed((): PlanId => {
  return PlanId.fromPlanId(store.state.main.company.plan_id);
});

const fetchCompanySdsesCountWithAll = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: store.state.main.company.uuid,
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
    companyId: store.state.main.company.uuid,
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
