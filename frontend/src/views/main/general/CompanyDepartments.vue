<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-row align-center">
      <v-dialog v-model="showCreateDialog" width="500" :retain-focus="false">
        <template #activator="dialogActivator">
          <v-tooltip bottom>
            <template #activator="tooltipActivator">
              <v-btn
                :disabled="!hasPermission(P.DEPARTMENT_CREATE)"
                class="ml-5 custom-form-item primary--text"
                outlined
                v-bind="{
                  ...tooltipActivator.attrs,
                  ...dialogActivator.attrs,
                }"
                v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
              >
                <v-icon left>mdi-plus</v-icon>
                部署を作成する
              </v-btn>
            </template>
            <span>新しく部署を作成します</span>
          </v-tooltip>
        </template>

        <v-card>
          <v-card-title class="text-h5 lighten-2"> 部署を作成 </v-card-title>
          <v-card-text>
            <v-form
              ref="form"
              v-model="isValidForm"
              @input="isValidForm = $event"
            >
              <v-text-field
                :value="newDepartmentForm.name"
                :rules="[required, isDepartmentName, hasNoComma]"
                name="name"
                label="部署名"
                type="text"
                outlined
                dense
                @input="newDepartmentForm.name = $event"
              />
            </v-form>
          </v-card-text>
          <v-divider></v-divider>
          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn
              color="cancel"
              text
              :loading="isCreating"
              @click="showCreateDialog = false"
              >キャンセル</v-btn
            >
            <v-btn
              color="primary"
              text
              :disabled="!isValidForm"
              :loading="isCreating"
              @click="createDepartment"
            >
              作成する
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>
    </div>
    <div class="d-flex flex-column">
      <CompanyDepartmentsTable :departments="departments" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { hasNoComma, isDepartmentName, required } from '@/lib/rule';
import CompanyDepartmentsTable from '@/views/components/views/company/CompanyDepartmentsTable.vue';
import { useDepartmentComposable } from '@/views/composables/main/general/useDepartment';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { computed, onMounted, reactive, ref } from 'vue';
import store from '@/store';
import { readDepartments } from '@/store/main/getters';

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const { isCreating, getCompanyDepartments, createCompanyDepartment } =
  useDepartmentComposable();
const newDepartmentForm = reactive({
  name: '',
});
const isValidForm = ref(false);
const showCreateDialog = ref(false);
const departments = computed(() => readDepartments(store));

const resetForm = () => {
  newDepartmentForm.name = '';
};

const createDepartment = async () => {
  await createCompanyDepartment(newDepartmentForm);
  showCreateDialog.value = false;
  resetForm();
  await getCompanyDepartments();
};

onMounted(async () => {
  await getCompanyDepartments();
});
</script>
