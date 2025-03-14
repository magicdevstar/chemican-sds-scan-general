<template>
  <div class="page-container">
    <div v-if="role !== RoleId.USER_ADMIN.value">
      {{ $t(m.pageViewPermission) }}
    </div>
    <template v-else-if="!hasInitializedError">
      <div class="d-flex flex-row align-center">
        <PeriodicExportFormDialog
          :is-open="isOpenCreateDialog"
          :operations="exportOperations"
          :sendable-users="sendableUsers"
          @create="createExportSetting"
          @onClose="closeCreateDialog"
        />
        <v-tooltip bottom nudge-top="20" max-width="530">
          <template #activator="{ on, attrs }">
            <div
              v-bind="
                isLimitSettings(exportSettings) ? { ...attrs } : undefined
              "
              v-on="isLimitSettings(exportSettings) ? { ...on } : undefined"
            >
              <v-btn
                class="create-button"
                outlined
                color="primary"
                :disabled="isLimitSettings(exportSettings)"
                @click="showCreateDialog"
              >
                <v-icon left>mdi-plus</v-icon>
                {{ $t(m.createLabel) }}
              </v-btn>
            </div>
          </template>
          <span>
            {{ $t(m.settingsLimitError, { count: MAX_SETTINGS }) }}
          </span>
        </v-tooltip>
        <v-spacer />
      </div>

      <div class="d-flex flex-column">
        <PeriodicExportTable
          :export-settings.sync="exportSettings"
          @updateExportSetting="updateExportSetting"
          @deleleExportSetting="deleleExportSetting"
        />
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { store } from '@/store/index';
import { RoleId } from '@/lib/enum';
import { readAssertedUserProfile } from '@/store/main/getters';
import {
  CreateCompanyPeriodicExportSettingRequest,
  GetCompanyPeriodicExportSetting,
  GetSendableCompanyUser,
  UpdateCompanyPeriodicExportSettingRequest,
} from '@/interfaces/api/general/company';
import PeriodicExportFormDialog, {
  ExportSettingForm,
} from '@/views/pages/companyPeriodicExport/PeriodicExportFormDialog.vue';
import PeriodicExportTable from '@/views/pages/companyPeriodicExport/PeriodicExportTable.vue';
import { useSdsesExport } from '@/composables/useSdsesExport';
import { readAssertedCompanyId } from '@/store/main/getters';
import { AxiosError, AxiosResponse } from 'axios';
import {
  dispatchCreateCompanyPeriodicExportSetting,
  dispatchDeleteCompanyPeriodicExportSetting,
  dispatchGetCompanyPeriodicExportSettings,
  dispatchGetSendableCompanyUsers,
  dispatchUpdateCompanyPeriodicExportSetting,
} from '@/store/main/actionsMain';
import { commitAddNotification } from '@/store/main/mutations';
import sharedMessages from '@/lib/shared-messages';

const MAX_SETTINGS = 10; // 有効な定期エクスポート設定の上限数

const m = defineMessages({
  createLabel: '定期エクスポートを新規作成する',
  createSuccess: '定期エクスポート設定を追加しました',
  pageViewPermission: '管理者でないため、このページを表示できません',
  settingsLimitError:
    '現在ご契約のプランでは、定期エクスポート設定ができるのは{count}件までです。{count}件を超える設定が必要な場合は、ケミカンメニューバー右上の「お問い合わせ」から追加オプションの購入をリクエストしてください。',
});

const { exportOperations, fetchCompanyExportOperations } = useSdsesExport();
const isOpenCreateDialog = ref(false);
const hasInitializedError = ref(false);
const exportSettings = ref<GetCompanyPeriodicExportSetting[]>([]);
const sendableUsers = ref<GetSendableCompanyUser[]>([]);
const role = readAssertedUserProfile(store).role.id;
const companyId = readAssertedCompanyId(store);

const showCreateDialog = () => {
  isOpenCreateDialog.value = true;
};

const closeCreateDialog = () => {
  isOpenCreateDialog.value = false;
};

const isLimitSettings = (
  settings: GetCompanyPeriodicExportSetting[]
): boolean => {
  return settings.filter((v) => v.enabled).length >= MAX_SETTINGS;
};

const createExportSetting = async (form: ExportSettingForm) => {
  const body: CreateCompanyPeriodicExportSettingRequest = {
    name: form.name,
    description: form.description,
    export_type: form.exportType,
    export_file_format: form.exportFileFormat,
    export_format: form.exportFormat,
    export_character_code:
      form.exportFileFormat !== 'Excel' ? form.exportCharacterCode : undefined,
    export_time: form.exportTime,
    export_frequency: form.exportFrequency,
    export_date_pattern:
      form.exportFrequency === 'monthly' ? form.exportDatePattern : undefined,
    export_day_of_week:
      form.exportFrequency === 'weekly' ? form.exportDayOfWeek : undefined,
    cc_user_ids: form.recipientCc,
  };

  try {
    const response: AxiosResponse =
      await dispatchCreateCompanyPeriodicExportSetting(store, {
        companyId,
        body,
      });
    if (response?.data) {
      commitAddNotification(store, {
        messageKey: m.createSuccess,
        color: 'success',
      });
      await fetchCompanyPeriodicExportSettings(companyId);
    }
  } catch (e) {
    if (e instanceof AxiosError) {
      const detail = e.response?.data.detail;
      commitAddNotification(store, {
        messageKey: sharedMessages.responseError,
        messageValues: {
          detail: detail ? detail : e.response?.data ?? e.message,
        },
        color: 'error',
      });
    } else {
      commitAddNotification(store, {
        messageKey: sharedMessages.genericError,
        color: 'error',
      });
    }
  }
};

const updateExportSetting = async (form: ExportSettingForm) => {
  if (!form.id) {
    console.error('不正な呼び出し');
    return;
  }

  const body: UpdateCompanyPeriodicExportSettingRequest = {
    name: form.name,
    description: form.description,
    export_type: form.exportType,
    export_file_format: form.exportFileFormat,
    export_format: form.exportFormat,
    export_character_code:
      form.exportFileFormat !== 'Excel' ? form.exportCharacterCode : undefined,
    export_time: form.exportTime,
    export_frequency: form.exportFrequency,
    export_date_pattern:
      form.exportFrequency === 'monthly' ? form.exportDatePattern : undefined,
    export_day_of_week:
      form.exportFrequency === 'weekly' ? form.exportDayOfWeek : undefined,
    cc_user_ids: form.recipientCc,
  };

  try {
    const response: AxiosResponse =
      await dispatchUpdateCompanyPeriodicExportSetting(store, {
        companyId,
        settingId: form.id,
        body,
      });
    if (response?.data) {
      commitAddNotification(store, {
        messageKey: m.createSuccess,
        color: 'success',
      });
      await fetchCompanyPeriodicExportSettings(companyId);
    }
  } catch (e) {
    if (e instanceof AxiosError) {
      const detail = e.response?.data.detail;
      commitAddNotification(store, {
        messageKey: sharedMessages.responseError,
        messageValues: {
          detail: detail ? detail : e.response?.data ?? e.message,
        },
        color: 'error',
      });
    } else {
      console.error(e);
      commitAddNotification(store, {
        messageKey: sharedMessages.genericError,
        color: 'error',
      });
    }
  }
};

const deleleExportSetting = async (
  exportSetting: GetCompanyPeriodicExportSetting | undefined
) => {
  if (exportSetting) {
    try {
      await dispatchDeleteCompanyPeriodicExportSetting(store, {
        companyId,
        settingId: exportSetting.id,
      });
      commitAddNotification(store, {
        messageKey: sharedMessages.subjectDeleted,
        messageValues: {
          subject: exportSetting.name,
        },
        color: 'success',
      });
      await fetchCompanyPeriodicExportSettings(companyId);
    } catch (e) {
      if (e instanceof AxiosError) {
        const detail = e.response?.data.detail;
        commitAddNotification(store, {
          messageKey: sharedMessages.responseError,
          messageValues: {
            detail: detail ? detail : e.response?.data ?? e.message,
          },
          color: 'error',
        });
      } else {
        console.error(e);
        commitAddNotification(store, {
          messageKey: sharedMessages.genericError,
          color: 'error',
        });
      }
    }
  } else {
    console.error('削除対象データが存在しない');
  }
};

const fetchCompanyPeriodicExportSettings = async (companyId: string) => {
  const response: AxiosResponse<GetCompanyPeriodicExportSetting[]> =
    await dispatchGetCompanyPeriodicExportSettings(store, {
      companyId,
    });
  if (response?.data) {
    exportSettings.value = response.data;
  }
};

const fetchSendableCompanyUsers = async (companyId: string) => {
  const response: AxiosResponse<GetSendableCompanyUser[]> =
    await dispatchGetSendableCompanyUsers(store, {
      companyId,
    });
  if (response?.data) {
    sendableUsers.value = response.data;
  }
};

onMounted(async () => {
  if (role !== RoleId.USER_ADMIN.value) {
    return;
  }
  // ダイアログ表示用の情報を取得
  await Promise.all([
    fetchCompanyPeriodicExportSettings(companyId),
    fetchCompanyExportOperations(companyId),
    fetchSendableCompanyUsers(companyId),
  ]).catch((e) => {
    hasInitializedError.value = true;
    if (e instanceof AxiosError) {
      const detail = e.response?.data.detail;
      commitAddNotification(store, {
        messageKey: sharedMessages.responseError,
        messageValues: {
          detail: detail ? detail : e.response?.data ?? e.message,
        },
        color: 'error',
      });
    } else {
      console.error(e);
      commitAddNotification(store, {
        messageKey: sharedMessages.genericError,
        color: 'error',
      });
    }
  });
});
</script>

<style lang="scss">
.page-container {
  display: flex;
  flex-direction: column;
  max-width: 100%;
  padding: 13px 50px 50px;
}

.create-button {
  border-color: $color-divide-line !important;
  color: #067857 !important;
  background-color: #fff !important;
  font-weight: bold !important;
  margin-bottom: 20px;
}
</style>
