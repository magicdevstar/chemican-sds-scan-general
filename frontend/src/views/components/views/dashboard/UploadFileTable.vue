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
            <span style="display: none">{{ isChange }}</span>
            <v-chip
              v-for="tag in file.tags"
              :key="tag.id"
              color="primary"
              class="ma-1"
              small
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
import { PropType, onMounted, ref, watch } from 'vue';
import { formatByteToMB } from '@/lib/formatter';
import { TagResponse } from '@/interfaces/model/general/tag';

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

const props = defineProps({
  files: {
    type: Array as PropType<Array<FileWithTag>>,
    default: () => [],
  },
  isChange: {
    type: Number,
    default: 0,
  },
});

const localFiles = ref<FileWithTag[]>([]);
const localIsChange = ref(0);

watch(
  () => props.isChange,
  (value) => {
    localIsChange.value = value;
  },
  { flush: 'sync' }
);

onMounted(async () => {
  localFiles.value = [...props.files];
});
</script>

<style scoped>
.files-table {
  td:nth-child(3) {
    min-width: 70px;
  }
  td:nth-child(2) {
    word-break: break-all;
  }
}
</style>
