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
                {{ $t(m.addTag) }}
              </v-btn>
            </template>
            <span>{{ $t(m.addTagName) }}</span>
          </v-tooltip>
        </template>

        <v-card>
          <v-card-title class="text-h5 lighten-2">
            {{ $t(m.addTagName) }}
          </v-card-title>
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
              {{ $t(sharedMessages.cancel) }}
            </v-btn>
            <v-btn
              color="primary"
              text
              :disabled="!newTagForm.name"
              @click="createCompanyTag"
            >
              {{ $t(sharedMessages.create) }}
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
import CompanyTagForm from '@/views/pages/companyTags/CompanyTagForm.vue';
import CompanyTagsTable from '@/views/pages/companyTags/CompanyTagsTable.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { useTagComposable } from '@/composables/useTag';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  addTag: 'タグを追加する',
  addTagName: 'タグ名の追加',
});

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
