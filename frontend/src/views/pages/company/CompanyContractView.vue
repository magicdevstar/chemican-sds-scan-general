<template>
  <div class="pa-12">
    <div class="font-weight-bold pb-8" :style="{ fontSize: '1rem !important' }">
      {{ $t(m.currentPlan) }}
    </div>
    <div class="text--secondary" :style="{ fontSize: '0.875rem' }">
      {{ getPlanDetail(props.planId) }}
    </div>
    <div class="my-10" :style="{ border: '1px solid #e0e0e0' }" />
    <v-container :style="{ fontSize: '0.875rem !important' }">
      <v-row>
        <v-col class="font-weight-bold" cols="2">{{
          $t(m.subscriptionDate)
        }}</v-col>
        <v-col>{{ formatDate(props.subscribedAt) }}</v-col>
      </v-row>
      <v-row>
        <v-col class="font-weight-bold" cols="2">{{ $t(m.renewalDate) }}</v-col>
        <v-col>{{ formatDate(props.renewedAt) }}</v-col>
      </v-row>
    </v-container>
  </div>
</template>

<script setup lang="ts">
import { PlanId } from '@/lib/enum';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';
import { formatToDate } from '@/utils/datetime';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  currentPlan: '現在のプラン',
  subscriptionDate: '契約日',
  renewalDate: '契約更新日',
});

const props = defineProps<{
  planId: number;
  subscribedAt?: string;
  renewedAt?: string;
}>();

const getPlanDetail = (planId: number) => {
  const plan = PlanId.fromPlanId(planId);

  const planName = $t(
    plan.value === PlanId.FREE.value
      ? sharedMessages.freePlan
      : sharedMessages.paidPlan
  );

  const maxUpload =
    plan.value === PlanId.PAID_UNLIMITED.value
      ? $t(sharedMessages.unlimited)
      : $t(sharedMessages.documentCounter, {
          count: plan.maxUpload,
        });

  return `${planName}(${maxUpload})`;
};

const formatDate = (at: string | undefined): string => {
  return at ? formatToDate(at) : $t(sharedMessages.noDataText).toString();
};
</script>
