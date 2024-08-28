<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-row align-center">
      <v-dialog v-model="dialog" width="500" :retain-focus="false">
        <template #activator="dialogActivator">
          <v-tooltip bottom>
            <template #activator="tooltipActivator">
              <v-btn
                :disabled="!hasPermission(P.TAG_CREATE)"
                class="ml-5 custom-form-item primary--text"
                outlined
                v-bind="{
                  ...tooltipActivator.attrs,
                  ...dialogActivator.attrs,
                }"
                v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
              >
                <v-icon left>mdi-plus</v-icon>
                タグを追加する
              </v-btn>
            </template>
            <span>タグ名の追加</span>
          </v-tooltip>
        </template>

        <v-card>
          <v-card-title class="text-h5 lighten-2"> タグ名の追加 </v-card-title>
          <v-card-text>
            <CompanyTagForm
              :form-data.sync="newTagForm"
              @update:isValidForm="isValidForm = $event"
            />
          </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="dialog = false">
              キャンセル
            </v-btn>
            <v-btn
              color="primary"
              text
              :disabled="!newTagForm.name"
              @click="createCompanyTag"
            >
              作成する
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>
    </div>
    <div class="d-flex flex-column">
      <CompanyTagsTable
        :tags.sync="tags"
        :is-loading="isLoading"
        @deleteCompanyTag="deleteCompanyTag"
        @updateCompanyTag="updateCompanyTag"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue';
import CompanyTagForm from '@/views/components/views/company/CompanyTagForm.vue';
import CompanyTagsTable from '@/views/components/views/company/CompanyTagsTable.vue';
import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { useTagComposable } from '@/views/composables/main/general/useTag';

const {
  dialog,
  isValidForm,
  isLoading,
  tags,
  newTagForm,
  getCompanyTag,
  deleteCompanyTag,
  createCompanyTag,
  updateCompanyTag,
} = useTagComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

onMounted(async () => {
  await getCompanyTag();
});
</script>
