<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left">{{ $t(sharedMessages.tagName) }}</th>
          <th class="text-left"></th>
        </tr>
      </thead>
      <tbody class="align-center">
        <tr v-for="tag in tags" :key="tag.id">
          <td>
            <v-icon color="primary" small> mdi-tag </v-icon>
            <v-chip
              :style="{
                backgroundColor: `rgba(${getColor(tag.color)}, 0.24)`,
                color: `rgba(${getColor(tag.color)}, 1)`,
              }"
            >
              {{ tag.name }}
            </v-chip>
          </td>
          <td>
            <div class="d-flex align-center justify-end">
              <v-tooltip bottom>
                <template #activator="tooltipEditor">
                  <v-btn
                    :disabled="!hasPermission(P.TAG_EDIT)"
                    class="ma-2"
                    icon
                    x-small
                    color="primary"
                    v-bind="{
                      ...tooltipEditor.attrs,
                    }"
                    v-on="{ ...tooltipEditor.on }"
                    @click="openUpdateDialog(tag)"
                  >
                    <v-icon>mdi-square-edit-outline</v-icon>
                  </v-btn>
                </template>
                <span>{{ $t(m.editTag) }}</span>
              </v-tooltip>
              <v-tooltip bottom>
                <template #activator="tooltipActivator">
                  <v-btn
                    :disabled="!hasPermission(P.TAG_DELETE)"
                    class="ma-2"
                    icon
                    x-small
                    color="error"
                    v-bind="{
                      ...tooltipActivator.attrs,
                    }"
                    v-on="{ ...tooltipActivator.on }"
                    @click="openDeleteDialog(tag)"
                  >
                    <v-icon>mdi-delete</v-icon>
                  </v-btn>
                </template>
                <span>{{ $t(m.deleteTag) }}</span>
              </v-tooltip>
            </div>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
    <CompanyTagFormDialog
      v-model="showTagFormDialog"
      :selected-tag="selectedTag"
      @submitted="() => emits('dataChanged')"
    />
    <CompanyTagDeleteDialog
      v-model="showTagDeleteDialog"
      :selected-tag="selectedTag"
      @deleted="() => emits('dataChanged')"
    />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { defineMessages } from '@/lib/i18n';
import CompanyTagFormDialog from '@/views/pages/companyTags/CompanyTagFormDialog.vue';
import CompanyTagDeleteDialog from '@/views/pages/companyTags/CompanyTagDeleteDialog.vue';
import { getColor } from '@/views/pages/companyTags/colors';

import { usePermissionComposable } from '@/composables/usePermission';
import { Tag } from '@/interfaces/model/general/tag';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  editTag: 'このタグを編集します。',
  deleteTag: 'このタグを削除します',
});

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

defineProps<{ tags: Tag[] }>();
const emits = defineEmits<{
  (e: 'dataChanged'): void;
}>();

const showTagFormDialog = ref(false);
const showTagDeleteDialog = ref(false);
const selectedTag = ref<Tag>();

const openUpdateDialog = (tag: Tag) => {
  selectedTag.value = { ...tag };
  showTagFormDialog.value = true;
};

const openDeleteDialog = (tag: Tag) => {
  selectedTag.value = { ...tag };
  showTagDeleteDialog.value = true;
};
</script>
