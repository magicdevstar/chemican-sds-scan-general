<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left"></th>
          <th class="text-left">ファイル名</th>
          <th class="text-left">サイズ</th>
          <th class="text-left">タグ</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(file, id) in files" :key="file.name">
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
            <v-icon @click.stop="$emit('addTag', file)"
              >mdi-server-plus</v-icon
            >
            <span style="display: none;">{{ isChange }}</span>
            <v-chip
              v-for="tag in file.tags"
              :key="tag.id"
              color="primary"
              class="ma-1"
              small
            >
              {{tag.name}}
            </v-chip>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </div>
</template>

<script setup lang="ts">
import { PropType, onMounted, ref, watch, reactive } from 'vue';

import { formatByteToMB } from '@/lib/formatter';
import { TagResponse } from '@/interfaces/model/general/tag';

export interface UploadFile {
  lastModified: number;
  lastModifiedDate: Object;
  name: string;
  size: number;
  type: string;
  webkitRelativePath: string;
}

const props = defineProps({
  files: {
    type: Array as PropType<Array<FileWithTag>>,
    default: () => [],
  },
  isChange: {
    type: Number,
    default: 0,
  }
});

interface FileWithTag extends File {
  tags: TagResponse[];
}

const files = ref<FileWithTag[]>([]);
const isChange = ref(0)

const addTagCalc = (index: number) => {
  const newTag = reactive({ id: 1, name: "New Tag" }); // Example tag
  if (!Array.isArray(files.value[index].tags)) {
    files.value[index].tags = reactive([]);
  }
  isChange.value += 1
  files.value[index].tags.splice(files.value[index].tags.length, 0, newTag);
};

watch(() => props.isChange, (value) => {
  isChange.value = value;
}, { flush: 'sync' });

onMounted(async() => {
  files.value = [...props.files]
})

</script>
