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
            {{ $t(m.addTag) }}
          </v-btn>
        </template>
        <span>{{ $t(sharedMessages.addTagName) }}</span>
      </v-tooltip>
    </div>
    <div class="d-flex flex-column">
      <CompanyTagsTable
        :tags.sync="tags"
        :is-loading="isLoading"
        @dataChanged="getCompanyTag"
      />
    </div>
    <CompanyTagFormDialog
      v-model="showTagFormDialog"
      @submitted="getCompanyTag"
    />
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import CompanyTagsTable from '@/views/pages/companyTags/CompanyTagsTable.vue';
import CompanyTagFormDialog from '@/views/pages/companyTags/CompanyTagFormDialog.vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { useTagComposable } from '@/composables/useTag';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  addTag: 'タグを追加する',
});

const { isLoading, tags, getCompanyTag } = useTagComposable();
const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const showTagFormDialog = ref(false);

onMounted(async () => {
  await getCompanyTag();
});
</script>
