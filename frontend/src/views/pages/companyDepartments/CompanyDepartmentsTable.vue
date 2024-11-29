<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left">{{ $t(sharedMessages.departmentName) }}</th>
          <th></th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="department in departments" :key="department.name">
          <td>
            {{ department.name }}
          </td>
          <td>
            <div class="d-flex align-center justify-end">
              <v-dialog
                :value="updateTarget?.uuid === department.uuid"
                width="500"
                :retain-focus="false"
              >
                <template #activator="dialogActivator">
                  <v-tooltip bottom>
                    <template #activator="tooltipActivator">
                      <v-btn
                        :disabled="!hasPermission(P.DEPARTMENT_EDIT)"
                        class="ma-2"
                        icon
                        x-small
                        color="primary"
                        v-bind="{
                          ...tooltipActivator.attrs,
                          ...dialogActivator.attrs,
                        }"
                        v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                        @click="showUpdateDialog(department)"
                      >
                        <v-icon>mdi-pencil</v-icon>
                      </v-btn>
                    </template>
                    <span>{{ $t(m.editDepartmentName) }}</span>
                  </v-tooltip>
                </template>
                <v-card>
                  <v-card-title class="text-h5 lighten-2">
                    {{ $t(m.editDepartmentNameTitle) }}
                  </v-card-title>
                  <v-card-text>
                    <v-form
                      ref="form"
                      v-model="isValidForm"
                      @input="isValidForm = $event"
                    >
                      <v-text-field
                        :value="updateDepartmentForm.name"
                        :rules="[required, isDepartmentName, hasNoComma]"
                        name="name"
                        :label="$t(sharedMessages.departmentName)"
                        type="text"
                        outlined
                        dense
                        @input="updateDepartmentForm.name = $event"
                      />
                    </v-form>
                  </v-card-text>
                  <v-divider></v-divider>
                  <v-card-actions>
                    <v-spacer></v-spacer>
                    <v-btn
                      color="cancel"
                      text
                      :loading="isUpdating"
                      @click="updateTarget = undefined"
                      >{{ $t(sharedMessages.cancel) }}</v-btn
                    >
                    <v-btn
                      color="primary"
                      text
                      :disabled="!isValidForm"
                      :loading="isUpdating"
                      @click="updateDepartment(department)"
                    >
                      {{ $t(sharedMessages.update) }}
                    </v-btn>
                  </v-card-actions>
                </v-card>
              </v-dialog>

              <v-dialog
                :value="deleteTarget?.uuid === department.uuid"
                width="500"
                :retain-focus="false"
              >
                <template #activator="dialogActivator">
                  <v-tooltip bottom>
                    <template #activator="tooltipActivator">
                      <v-btn
                        :disabled="!hasPermission(P.DEPARTMENT_DELETE)"
                        class="ma-2"
                        icon
                        x-small
                        color="error"
                        v-bind="{
                          ...tooltipActivator.attrs,
                          ...dialogActivator.attrs,
                        }"
                        v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                        @click="deleteTarget = department"
                      >
                        <v-icon>mdi-delete</v-icon>
                      </v-btn>
                    </template>
                    <span>{{ $t(sharedMessages.deleteActionDepartment) }}</span>
                  </v-tooltip>
                </template>

                <v-card>
                  <v-card-title class="text-h5 lighten-2">{{
                    $t(sharedMessages.deleteActionDepartmentTitle)
                  }}</v-card-title>
                  <v-card-text>{{
                    $t(sharedMessages.operationIrreversible)
                  }}</v-card-text>
                  <v-divider></v-divider>
                  <v-card-actions>
                    <v-btn
                      color="error"
                      text
                      :loading="isDeleting"
                      @click="deleteDepartment(department)"
                      >{{ $t(sharedMessages.deleteAction) }}</v-btn
                    >
                    <v-spacer></v-spacer>
                    <v-btn
                      color="primary"
                      text
                      :loading="isDeleting"
                      @click="deleteTarget = undefined"
                      >{{ $t(sharedMessages.cancel) }}</v-btn
                    >
                  </v-card-actions>
                </v-card>
              </v-dialog>
            </div>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue';
import { hasNoComma, isDepartmentName, required } from '@/lib/rule';
import { Department } from '@/interfaces/model/general/department';
import { usePermissionComposable } from '@/composables/usePermission';
import { useDepartmentComposable } from '@/composables/useDepartment';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  editDepartmentName: '部署名を編集します',
  editDepartmentNameTitle: '部署名を編集',
  deleteDepartment: 'この部署を削除します',
  deleteDepartmentTitle: '部署を削除しますか？',
});

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const {
  isUpdating,
  isDeleting,
  getCompanyDepartments,
  updateCompanyDepartment,
  deleteCompanyDepartment,
} = useDepartmentComposable();

defineProps<{
  departments: Department[];
}>();

const isValidForm = ref(false);
const updateTarget = ref<Department>();
const deleteTarget = ref<Department>();
const updateDepartmentForm = reactive({
  name: '',
});
const resetForm = () => {
  updateDepartmentForm.name = '';
};

const showUpdateDialog = (department: Department) => {
  updateTarget.value = department;
  updateDepartmentForm.name = department.name;
};
const updateDepartment = async (department: Department) => {
  await updateCompanyDepartment(department.uuid, {
    name: updateDepartmentForm.name,
  });
  resetForm();
  updateTarget.value = undefined;
  await getCompanyDepartments();
};

const deleteDepartment = async (department: Department) => {
  await deleteCompanyDepartment(department.uuid);
  deleteTarget.value = undefined;
  await getCompanyDepartments();
};
</script>
