<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left"></th>
          <th class="text-left">{{ $t(m.fileName) }}</th>
          <th class="text-left">{{ $t(m.size) }}</th>
          <th class="text-left">{{ $t(m.tag) }}</th>
          <th class="text-left">{{ $t(m.tags) }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="file in files" :key="file.name">
          <td>
            <v-icon @click.stop="$emit('showPdf', file)"
              >mdi-file-document-outline</v-icon
            >
          </td>
          <td>{{ file.name }}</td>
          <td @click="$emit('showPdf', file)">
            {{ formatByteToMB(file.size) }} MB
          </td>
          <td>
            <v-icon @click.stop="$emit('addTag', file)">mdi-server-plus</v-icon>
          </td>
          <td>
            <v-chip v-for="tag in file.tags" :key="tag.id">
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
import { TagResponse } from '@/interfaces/model/general/tag';
import { defineMessages } from '@/lib/i18n';

const m = defineMessages({
  fileName: 'ファイル名',
  size: 'サイズ',
  tag: 'タグ',
  tags: 'Tags',
});

export interface UploadFile {
  lastModified: number;
  lastModifiedDate: unknown;
  name: string;
  size: number;
  type: string;
  webkitRelativePath: string;
}

interface FileWithTag extends File {
  tags: TagResponse[];
}

defineProps({
  files: {
    type: Array as PropType<Array<FileWithTag>>,
    default: () => [],
  },
});
</script>
