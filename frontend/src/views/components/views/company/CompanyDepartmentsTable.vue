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
          <td class="d-flex align-center justify-end">
            <v-dialog
              :value="deleteTarget === department.uuid"
              width="500"
              :retain-focus="false"
            >
              <template v-slot:activator="dialogActivator">
                <v-tooltip bottom>
                  <template v-slot:activator="tooltipActivator">
                    <v-btn
                      class="ma-2"
                      icon
                      x-small
                      color="error"
                      v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                      @click="deleteTarget = department.uuid"
                      v-bind="{
                        ...tooltipActivator.attrs,
                        ...dialogActivator.attrs,
                      }"
                    >
                      <v-icon>mdi-delete</v-icon>
                    </v-btn>
                  </template>
                  <span>この部署を削除</span>
                </v-tooltip>
              </template>

              <v-card>
                <v-card-title class="text-h5 lighten-2">部署を削除しますか？</v-card-title>
                <v-card-text>この操作は取り消すことができません</v-card-text>
                <v-divider></v-divider>
                <v-card-actions>
                  <v-btn color="error" text @click="deleteDepartment(department.uuid)">削除する</v-btn>
                  <v-spacer></v-spacer>
                  <v-btn color="primary" text @click="deleteTarget = ''">キャンセル</v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { Department } from '@/interfaces/model/general/department';
import { useDepartmentComposable } from '@/views/composables/main/general/useDepartment';

const { getCompanyDepartments, deleteCompanyDepartment } = useDepartmentComposable();

defineProps<{
  departments: Department[];
}>();

const deleteTarget = ref('');

const deleteDepartment = async (departmentId: string) => {
  await deleteCompanyDepartment(departmentId)
  deleteTarget.value = '';
  await getCompanyDepartments();
};
</script>
