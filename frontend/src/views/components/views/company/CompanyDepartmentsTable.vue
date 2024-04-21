<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left">部署名</th>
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
                <template v-slot:activator="dialogActivator">
                  <v-tooltip bottom>
                    <template v-slot:activator="tooltipActivator">
                      <v-btn
                        :disabled="!hasPermission(P.DEPARTMENT_EDIT)"
                        class="ma-2"
                        icon
                        x-small
                        color="primary"
                        v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                        @click="showUpdateDialog(department)"
                        v-bind="{
                          ...tooltipActivator.attrs,
                          ...dialogActivator.attrs,
                        }"
                      >
                        <v-icon>mdi-pencil</v-icon>
                      </v-btn>
                    </template>
                    <span>部署名を編集します</span>
                  </v-tooltip>
                </template>
                <v-card>
                  <v-card-title class="text-h5 lighten-2">
                    部署名を編集
                  </v-card-title>
                  <v-card-text>
                    <v-form ref="form" v-model="isValidForm" @input="isValidForm = $event">
                      <v-text-field
                        :value="updateDepartmentForm.name"
                        @input="updateDepartmentForm.name = $event"
                        :rules="[required, isDepartmentName]"
                        name="name"
                        label="部署名"
                        type="text"
                        outlined
                        dense
                      />
                    </v-form>
                  </v-card-text>
                  <v-divider></v-divider>
                  <v-card-actions>
                    <v-spacer></v-spacer>
                    <v-btn color="cancel" text @click="updateTarget = undefined" :loading="isUpdating">キャンセル</v-btn>
                    <v-btn
                      color="primary"
                      text
                      @click="updateDepartment(department)"
                      :disabled="!isValidForm"
                      :loading="isUpdating"
                    >
                      更新する
                    </v-btn>
                  </v-card-actions>
                </v-card>
              </v-dialog>

              <v-dialog
                :value="deleteTarget?.uuid === department.uuid"
                width="500"
                :retain-focus="false"
              >
                <template v-slot:activator="dialogActivator">
                  <v-tooltip bottom>
                    <template v-slot:activator="tooltipActivator">
                      <v-btn
                        :disabled="!hasPermission(P.DEPARTMENT_DELETE)"
                        class="ma-2"
                        icon
                        x-small
                        color="error"
                        v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                        @click="deleteTarget = department"
                        v-bind="{
                          ...tooltipActivator.attrs,
                          ...dialogActivator.attrs,
                        }"
                      >
                        <v-icon>mdi-delete</v-icon>
                      </v-btn>
                    </template>
                    <span>この部署を削除します</span>
                  </v-tooltip>
                </template>

                <v-card>
                  <v-card-title class="text-h5 lighten-2">部署を削除しますか？</v-card-title>
                  <v-card-text>この操作は取り消すことができません</v-card-text>
                  <v-divider></v-divider>
                  <v-card-actions>
                    <v-btn
                      color="error"
                      text
                      @click="deleteDepartment(department)"
                      :loading="isDeleting"
                    >削除する</v-btn>
                    <v-spacer></v-spacer>
                    <v-btn
                      color="primary"
                      text
                      @click="deleteTarget = undefined"
                      :loading="isDeleting"
                    >キャンセル</v-btn>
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
import { isDepartmentName, required } from '@/lib/rule';
import { Department } from '@/interfaces/model/general/department';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { useDepartmentComposable } from '@/views/composables/main/general/useDepartment';

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const {  isUpdating, isDeleting, getCompanyDepartments, updateCompanyDepartment, deleteCompanyDepartment } = useDepartmentComposable();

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
}

const showUpdateDialog = (department: Department) => {
  updateTarget.value = department;
  updateDepartmentForm.name = department.name;
};
const updateDepartment = async (department: Department) => {
  await updateCompanyDepartment(department.uuid, { name: updateDepartmentForm.name })
  resetForm();
  updateTarget.value = undefined;
  await getCompanyDepartments();
};

const deleteDepartment = async (department: Department) => {
  await deleteCompanyDepartment(department.uuid)
  deleteTarget.value = undefined;
  await getCompanyDepartments();
};
</script>
