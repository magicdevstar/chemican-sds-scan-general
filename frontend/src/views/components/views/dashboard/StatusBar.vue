<template>
  <div class="">
    <template
      ><v-alert
        dense
        type="error"
        v-if="
          !store.state.main.userProfile.is_active && timeRemaining !== null
        ">
        <div>
          ご本人様確認メールに記載のURLをクリックして、本人確認手続きを完了させてください。<span
            v-if="timeRemaining.unit === 'hours'"
            >あと{{ timeRemaining.value }}時間</span
          >
          <span v-else>あと{{ timeRemaining.value }}日</span
          >以内に完了しない場合、ログインができなくなります。
        </div>
        <div>
          本人確認メールが届かない方は<a
            @click="dialog = true"
            class="resend-email"
            >こちら</a
          >
        </div>
      </v-alert></template
    >
    <div class="status-bar wrap-container d-flex align-center">
      <v-chip label class="status">
        <div v-if="plan === PlanId.FREE"><span class="accent-font">{{ plan.text }}</span>を利用中</div>
        <div v-else><span class="accent-font">{{ role }}</span>権限で利用中</div>
      </v-chip>
      <v-spacer></v-spacer>
      <v-chip label class="status">
        登録SDS件数
        <span class="pl-3 accent-font">
          {{ total }}件（データ化完了 {{ done }}件） /
          {{ plan.maxUploadText }}
        </span>
      </v-chip>
    </div>
    <template>
      <v-row justify="center">
        <v-dialog v-model="dialog" persistent max-width="600px">
          <v-card>
            <v-card-title>
              <span class="text-h5">ご本人様確認メールの再送</span>
            </v-card-title>
            <v-card-text>
              <v-container>
                <div class="text-h5 mb-5">
                  登録済みメールアドレス：<br />{{
                    store.state.main.userProfile.email
                  }}
                </div>
                <div class="red--text">
                  <div>
                    メールアドレスが違う場合、右上メニューから「ユーザーページ」に移動し、メールアドレスを変更してください。
                  </div>

                  <div>変更後は再ログインが必要です。</div>
                </div>
              </v-container>
            </v-card-text>
            <v-card-actions>
              <v-spacer></v-spacer>
              <v-btn class="ml-3" @click="dialog = false"> キャンセル </v-btn>
              <v-btn
                color="primary"
                class="ml-3"
                @click="regenerateActivationMail">
                再送信
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-dialog>
      </v-row>
    </template>

    <!-- <div class="global-message-container wrap-container d-flex align-center">
      <div class="global-message">2022/6/5 システムメンテナンスのお知らせ</div>
    </div> -->
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue';
import {
  dispatchGetCompanySdsesCount,
  dispatchRegenerateActivationMail,
} from '@/store/main/actionsMain';
import { PlanId, RoleId, StatusId } from '@/lib/enum';
import { store } from '@/store/index';
import { readUserProfile } from '@/store/main/getters';

const dialog = ref(false);
const total = ref(0);
const done = ref(0);
const keywordList = ref<Array<string>>([]);
const uploadingToCompletedStatusIdList = ref<Array<number>>([
  ...StatusId.uploadingToCompletedValues(),
]);
const secondCheckDoneToCompletedStatusIdList = ref<Array<number>>([
  ...StatusId.secondCheckDoneToCompletedValues(),
]);

const role = computed(() => RoleId.fromRoleId(readUserProfile(store).role.id).text);
const plan = computed((): PlanId => {
  return PlanId.fromPlanId(store.state.main.company.plan_id);
});

const fetchCompanySdsesCountWithAll = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: store.state.main.company.uuid,
    keywordList: keywordList.value,
    statusIdList: uploadingToCompletedStatusIdList.value,
  });
  if (res) {
    total.value = res.data.total;
  }
};

const fetchCompanySdsesCountWithDone = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: store.state.main.company.uuid,
    keywordList: keywordList.value,
    statusIdList: secondCheckDoneToCompletedStatusIdList.value,
  });
  if (res) {
    done.value = res.data.total;
  }
};

const regenerateActivationMail = async (): Promise<void> => {
  const data = {
    email: store.state.main.userProfile.email,
  };
  await dispatchRegenerateActivationMail(store, data);
  dialog.value = false;
};

const isLessThanOneDay = computed((): boolean => {
  return timeRemaining.value !== null && timeRemaining.value < 24;
});

const timeRemaining = computed(
  (): { value: number; unit: 'hours' | 'days' } | null => {
    const createdAt = new Date(store.state.main.userProfile.created_at);
    const now = new Date();
    const twoWeeksLater = new Date(createdAt);
    twoWeeksLater.setDate(createdAt.getDate() + 14); // 有効期間は2週間

    const diffTime = twoWeeksLater.getTime() - now.getTime();
    const diffHours = Math.floor(diffTime / (1000 * 60 * 60)); // 残り時間を計算（切り捨て）

    if (diffHours <= 0) return null; // 有効期間が過ぎている場合はnullを返す

    if (diffHours < 24) return { value: diffHours, unit: 'hours' }; // 残り時間が24時間未満の場合は時間で返す

    const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24)); // 24時間以上の場合、日数を計算
    return { value: diffDays, unit: 'days' }; // 日数を返す
  }
);

onMounted(() => {
  fetchCompanySdsesCountWithAll();
  fetchCompanySdsesCountWithDone();
});
</script>
<style lang="scss" scoped>
a.resend-email {
  color: #0075c2;
  cursor: pointer;
}
</style>
