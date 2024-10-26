<template>
  <div>
    <v-simple-table class="table-content files-table">
      <thead>
        <tr>
          <th class="text-left"></th>
          <th class="text-left">ファイル名</th>
          <th class="text-left">サイズ</th>
          <th class="text-left">タグ</th>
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
            <v-chip
              v-for="tag in file.tags"
              :key="tag.id"
              :style="{
                backgroundColor: getTagColor(tag.color).backgroundColor,
                color: getTagColor(tag.color).textColor,
                borderRadius: '4px',
              }"
              small
              close
              class="mx-1 tag-chip"
              @click:close="emits('removeTag', tag.id, file.name)"
            >
              {{ tag.name }}
            </v-chip>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </div>
</template>

<script setup lang="ts">
import { PropType } from 'vue';
import { formatByteToMB } from '@/lib/formatter';
import SelectedTagsAutocomplete from '@/views/dashboard/SelectedTagsAutocomplete.vue';
import { FileWithTag } from './SdsUploadPage.vue';
import { Tag } from '@/interfaces/model/general/tag';
import { getTagColor } from '@/lib/tag';

const props = defineProps({
  files: {
    type: Array as PropType<Array<FileWithTag>>,
    default: () => [],
  },
});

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
.tag-chip {
  ::v-deep {
    .v-icon {
      color: rgb(0, 0, 0, 0.54);
    }
  }
}
</style>
