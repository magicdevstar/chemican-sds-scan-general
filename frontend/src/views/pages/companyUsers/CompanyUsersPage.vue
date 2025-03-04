<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-row align-center">
      <v-tooltip bottom>
        <template #activator="tooltipActivator">
          <v-btn
            :disabled="!hasPermission(P.USER_INVITE)"
            class="ml-5 custom-form-item"
            outlined
            color="primary"
            v-bind="{ ...tooltipActivator.attrs }"
            v-on="{ ...tooltipActivator.on }"
            @click="isUserInviteDialogVisible = true"
          >
            <v-icon left>mdi-plus</v-icon>
            {{ $t(m.addMember) }}
          </v-btn>
        </template>
        <span>{{ $t(m.inviteSameCompanyMembers) }}</span>
      </v-tooltip>
      <v-btn
        outlined
        class="ml-5 custom-form-item primary--text"
        @click="toggleFilterPanel"
      >
        <v-icon left>mdi-filter</v-icon>
        {{ $t(sharedMessages.filter) }}
      </v-btn>
      <v-spacer />
      <v-tooltip bottom>
        <template #activator="tooltipActivator">
          <v-btn
            :disabled="!hasPermission([P.USER_INVITE, P.USER_EDIT])"
            class="ml-5 custom-form-item"
            outlined
            v-bind="{ ...tooltipActivator.attrs }"
            v-on="{ ...tooltipActivator.on }"
            @click="handleCsvDownload"
          >
            <v-icon left>mdi-download</v-icon>
            {{ $t(sharedMessages.csvDownload) }}
          </v-btn>
        </template>
        <span>{{ $t(m.downloadAllUsersCsv) }}</span>
      </v-tooltip>
      <v-tooltip bottom>
        <template #activator="tooltipActivator">
          <input
            ref="inputCsvFile"
            style="display: none"
            type="file"
            accept="text/csv"
            @change="handleChangeInput"
            @click="handleClickInput"
          />
          <v-btn
            :disabled="!hasPermission([P.USER_INVITE, P.USER_EDIT])"
            class="ml-5 custom-form-item"
            outlined
            v-bind="{ ...tooltipActivator.attrs }"
            v-on="{ ...tooltipActivator.on }"
            @click="handleUploadButtonClick"
          >
            <v-icon left>mdi-upload</v-icon>
            {{ $t(m.csvUpload) }}
          </v-btn>
        </template>
        <span>{{ $t(m.uploadCsvAddUpdateUsers) }}</span>
      </v-tooltip>
    </div>
    <div
      v-if="hasFilterCriteria"
      style="display: flex; justify-content: space-between"
    >
      <div class="py-2 pl-4">
        <div class="d-flex flex-column justify-content-start">
          <span v-if="hasFilterCriteria" class="mr-2 mb-1 body-2">
            {{ $t(sharedMessages.currentSearchCriteria) }} :
          </span>
          <div class="d-flex align-left justify-content-start chip-container">
            <div v-if="filterCriteria.name">
              {{ $t(sharedMessages.fullName) }}:
              <v-chip close small class="mr-2" @click:close="removeNameFilter">
                {{ filterCriteria.name }}
              </v-chip>
            </div>

            <div v-if="filterCriteria.email">
              Email:
              <v-chip close small class="mr-2" @click:close="removeEmailFilter">
                {{ filterCriteria.email }}
              </v-chip>
            </div>

            <div v-if="filterCriteria.departments.length">
              {{ $t(sharedMessages.department) }}:
              <v-chip
                v-for="department in filterCriteria.departments"
                :key="department.uuid"
                close
                small
                class="mr-2"
                @click:close="removeDepartmentFilter(department.uuid)"
              >
                {{ department.name }}
              </v-chip>
            </div>
          </div>
        </div>
      </div>
      <v-btn class="text-decoration-underline" text @click="resetFilters">
        {{ $t(sharedMessages.clearFilters) }}
      </v-btn>
    </div>

    <v-expand-transition>
      <div v-if="isFilterPanelVisible" class="filter-pane">
        <v-sheet class="pa-5" rounded="lg">
          <v-card-title class="d-flex justify-start">
            <span class="py-1 rounded accent-font">
              <v-icon>mdi-filter</v-icon> {{ $t(sharedMessages.filter) }}
            </span>
          </v-card-title>
          <v-card-text>
            <v-row>
              <v-col cols="3" class="p-2">
                <span class="subtitle-2">{{
                  $t(sharedMessages.fullName)
                }}</span>
                <v-text-field
                  v-model="filterCriteriaTemp.name"
                  class="pt-2 pb-2"
                  type="plain"
                  outlined
                  dense
                ></v-text-field>
              </v-col>
              <v-col cols="3" class="p-2">
                <span class="subtitle-2">Email</span>
                <v-text-field
                  v-model="filterCriteriaTemp.email"
                  class="pt-2 pb-2"
                  type="plain"
                  outlined
                  dense
                ></v-text-field>
              </v-col>
              <v-col cols="3" class="p-2">
                <span class="subtitle-2">{{
                  $t(sharedMessages.department)
                }}</span>
                <v-select
                  v-model="filterCriteriaTemp.departments"
                  :items="filteredDepartments"
                  item-value="uuid"
                  item-text="name"
                  multiple
                  :placeholder="$t(sharedMessages.selectPlease)"
                  return-object
                >
                  <template #prepend-item>
                    <v-text-field
                      v-model="searchDepartmentText"
                      prepend-inner-icon="mdi-magnify"
                      outlined
                      hide-details
                      class="mr-2 ml-2"
                      dense
                    ></v-text-field>
                  </template>
                </v-select>
              </v-col>
            </v-row>
          </v-card-text>
          <v-card-actions class="justify-end">
            <v-btn color="cancel" text @click="cancelFilters">
              {{ $t(sharedMessages.close) }}
            </v-btn>
            <v-btn color="primary" text @click="applyFilters">
              {{ $t(sharedMessages.apply) }}
            </v-btn>
          </v-card-actions>
        </v-sheet>
      </div>
    </v-expand-transition>

    <div class="d-flex flex-column">
      <CompanyUsersTable
        :users.sync="filteredUsers"
        :selectable-departments="selectableDepartments"
        @deleted="fetchUsers"
        @updated="fetchUsers"
      />
    </div>
    <UserInviteDialog
      v-model="isUserInviteDialogVisible"
      :selectable-departments="selectableDepartments"
      @invited="fetchUsers"
    />
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue';
import Encoding from 'encoding-japanese';
import store from '@/store';
import { commitAddNotification } from '@/store/main/mutations';
import {
  dispatchGetCompanyDepartments,
  dispatchGetCompanyUserCsv,
  dispatchPostCompanyUserCsv,
} from '@/store/main/actionsMain';
import { readCompanyId, readDepartments } from '@/store/main/getters';
import CompanyUsersTable from '@/views/pages/companyUsers/CompanyUsersTable.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { useUserComposable } from '@/composables/useUser';
import UserInviteDialog from '@/views/pages/companyUsers/UserInviteDialog.vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { departmentNamePattern } from '@/lib/regex';

const m = defineMessages({
  addMember: 'メンバーを追加する',
  inviteSameCompanyMembers: '同じ企業のメンバーを招待します',
  downloadAllUsersCsv: '同じ企業の全ユーザーをCSVファイルでダウンロードします',
  csvUpload: 'CSVアップロード',
  uploadCsvAddUpdateUsers:
    'CSVファイルをアップロードしてユーザーを追加、更新します',
  csvFileError: 'CSVファイルを選択してください。',
});

const { users, getCompanyUser } = useUserComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

interface Department {
  uuid: string;
  name: string;
  companyId: string;
  createdAt: string;
  updatedAt: string;
  deletedAt: string;
}

const isUserInviteDialogVisible = ref(false);
const isFilterPanelVisible = ref(false);
const filterCriteria = ref({
  email: '',
  departments: [] as Department[],
});

// 一時的なフィルター設定オブジェクト
const filterCriteriaTemp = ref({
  email: '',
  departments: [] as Department[],
});

const inputCsvFile = ref<HTMLInputElement | null>(null);
const selectableDepartments = computed(() => readDepartments(store));
const searchDepartmentText = ref<string>('');

const removeNameFilter = () => {
  filterCriteria.value.name = '';
  filterCriteriaTemp.value.name = '';
  applyFilters();
};

const removeEmailFilter = () => {
  filterCriteria.value.email = '';
  filterCriteriaTemp.value.email = '';
  applyFilters();
};

const removeDepartmentFilter = (uuid: string) => {
  filterCriteria.value.departments = filterCriteria.value.departments.filter(
    (department) => department.uuid !== uuid
  );
  filterCriteriaTemp.value.departments =
    filterCriteriaTemp.value.departments.filter(
      (department) => department.uuid !== uuid
    );
  applyFilters();
};

const fetchUsers = async () => {
  await getCompanyUser();
  /* ログの確認 */
  console.log("ユーザーsortの確認",users.value);
};

const toggleFilterPanel = () => {
  isFilterPanelVisible.value = !isFilterPanelVisible.value;
};

const cancelFilters = () => {
  isFilterPanelVisible.value = false;
  console.log(users.value);
};

const applyFilters = () => {
  filterCriteria.value = { ...filterCriteriaTemp.value };
  fetchUsers();
};

const resetFilters = () => {
  filterCriteria.value = {
    email: '',
    departments: [],
  };
  filterCriteriaTemp.value = { ...filterCriteria.value };
  applyFilters();
};

const filteredDepartments = computed(() => {
  if (searchDepartmentText.value === '') {
    return selectableDepartments.value;
  }
  return selectableDepartments.value.filter((item) => {
    const departmentName = `${item.name}`.toLowerCase();
    return departmentName.includes(searchDepartmentText.value.toLowerCase());
  });
});

const filteredUsers = computed(() => {
  return users.value.filter((user) => {
    const matchesName = filterCriteria.value.name
      ? `${user.last_name}${user.middle_name}${user.first_name}`.includes(
          filterCriteria.value.name
        )
      : true;
    const matchesEmail = filterCriteria.value.email
      ? user.email.includes(filterCriteria.value.email)
      : true;
    const matchesDepartment = filterCriteria.value.departments.length
      ? filterCriteria.value.departments.some((selectedDept) =>
          user.departments.some((dept) => dept.uuid === selectedDept.uuid)
        )
      : true;
    return matchesName && matchesEmail && matchesDepartment;
  });
});

const hasFilterCriteria = computed(() => {
  return (
    filterCriteria.value.name ||
    filterCriteria.value.email ||
    filterCriteria.value.departments.length > 0
  );
});

const handleCsvDownload = async () => {
  const res = await dispatchGetCompanyUserCsv(store, {
    companyId: readCompanyId(store),
  });
  if (res) {
    const unicodeArray = Encoding.stringToCode(res.data);
    const sjisArray = Encoding.convert(unicodeArray, 'SJIS', 'UNICODE');
    const blob = new Blob([new Uint8Array(sjisArray)], {
      type: 'text/csv;charset=shift-jis;',
    });

    const link = document.createElement('a');
    link.href = URL.createObjectURL(blob);
    link.download = 'users.csv';
    link.click();
    URL.revokeObjectURL(link.href);
  }
};

const handleUploadButtonClick = () => {
  const input = inputCsvFile.value;
  if (input) {
    input.click();
  }
};

const handleChangeInput = async (e: Event) => {
  try {
    const target = e.target as HTMLInputElement;
    const file = target.files?.[0];
    if (!file) {
      return;
    }
    if (file.type !== 'text/csv') {
      commitAddNotification(store, {
        messageKey: m.csvFileError,
        color: 'error',
      });
      return;
    }
    await dispatchPostCompanyUserCsv(store, {
      companyId: readCompanyId(store),
      file,
    });
    await fetchUsers();
  } catch (e) {
    console.error(e);
  }
};

const handleClickInput = async (e: Event) => {
  const target = e.target as HTMLInputElement;
  // 同じ名前のファイルを選択してもchangeイベントが発火するようにする
  target.value = '';
};

onMounted(async () => {
  await fetchUsers();
  await dispatchGetCompanyDepartments(store, {
    companyId: readCompanyId(store),
  });
});
</script>

<style scoped lang="scss">
.chip-container {
  display: flex;
  flex-direction: column;
}
</style>
