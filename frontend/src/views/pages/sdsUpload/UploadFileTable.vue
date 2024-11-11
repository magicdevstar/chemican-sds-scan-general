<template>
  <div>
    <v-simple-table class="table-content files-table">
      <thead>
        <tr>
          <th class="text-left"></th>
          <th class="text-left">{{ $t(m.fileName) }}</th>
          <th class="text-left">{{ $t(m.size) }}</th>
          <th class="text-left">{{ $t(sharedMessages.tag) }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="file in props.files" :key="file.name">
          <td>
            <v-icon @click.stop="emits('showPdf', file)"
              >mdi-file-document-outline</v-icon
            >
          </td>
          <td>{{ file.name }}</td>
          <td @click="emits('showPdf', file)">
            {{ formatByteToMB(file.size) }} MB
          </td>
          <td>
            <SelectedTagsAutocomplete
              :file-name="file.name"
              :selected-tag-ids="file.tags?.map((tag) => tag.id)"
              @updateTags="updateTags"
            />
            <TagChip
              v-for="tag in file.tags"
              :key="tag.id"
              :tag="tag"
              add-class="mx-1"
              @closeEvent="emits('removeTag', tag.id, file.name)"
            />
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </div>
</template>

<script setup lang="ts">
import { formatByteToMB } from '@/lib/formatter';
import SelectedTagsAutocomplete from '@/views/dashboard/SelectedTagsAutocomplete.vue';
import { FileWithTag } from './SdsUploadPage.vue';
import { Tag } from '@/interfaces/model/general/tag';
import TagChip from '@/components/TagChip.vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  fileName: 'ファイル名',
  size: 'サイズ',
});

const props = defineProps<{ files: FileWithTag[] }>();

const emits = defineEmits<{
  (e: 'showPdf', file: File): void;
  (e: 'updateTags', tags: Tag[], ileName: string): void;
  (e: 'removeTag', tagId: number, ileName: string): void;
}>();

const updateTags = (tags: Tag[], fileName: string) =>
  emits('updateTags', tags, fileName);
</script>

<style scoped lang="scss">
.files-table {
  td:nth-child(3) {
    min-width: 70px;
  }
  td:nth-child(2) {
    word-break: break-all;
  }
}
</style>
