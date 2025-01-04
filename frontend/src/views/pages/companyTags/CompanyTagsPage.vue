<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-row align-center">
      <v-tooltip bottom>
        <template #activator="tooltipActivator">
          <v-btn
            :disabled="!hasPermission(P.TAG_CREATE)"
            class="ml-5 custom-form-item primary--text"
            outlined
            v-bind="{
              ...tooltipActivator.attrs,
            }"
            v-on="{ ...tooltipActivator.on }"
            @click="showTagFormDialog = true"
          >
            <v-icon left>mdi-plus</v-icon>
            タグを追加する
          </v-btn>
        </template>
        <span>タグ名の追加</span>
      </v-tooltip>
    </div>
    <div class="d-flex flex-column">
      <CompanyTagsTable
        :tags.sync="tags"
        :is-loading="isLoading"
        @deleteCompanyTag="deleteCompanyTag"
        @updateCompanyTag="updateCompanyTag"
      />
    </div>
    <CompanyTagFormDialog
      v-model="showTagFormDialog"
      @created="getCompanyTag"
    />
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import CompanyTagsTable from '@/views/pages/companyTags/CompanyTagsTable.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { useTagComposable } from '@/composables/useTag';
import CompanyTagFormDialog from '@/views/pages/companyTags/CompanyTagFormDialog.vue';

const { isLoading, tags, getCompanyTag, deleteCompanyTag, updateCompanyTag } =
  useTagComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const showTagFormDialog = ref(false);

onMounted(async () => {
  await getCompanyTag();
});
</script>
