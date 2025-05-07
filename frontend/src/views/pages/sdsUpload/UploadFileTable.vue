<template>
  <div>
    <v-simple-table class="table-content files-table">
      <thead>
        <tr>
          <th>
            <v-checkbox
              :indeterminate="isIndeterminateCheckBox"
              :input-value="checkList.every((l) => l)"
              color="gray"
              @change="toggleAllCheck"
            />
          </th>
          <th class="text-left"></th>
          <th class="text-left">{{ $t(m.fileName) }}</th>
          <th class="text-left">{{ $t(m.size) }}</th>
          <th class="text-left">{{ $t(sharedMessages.tag) }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(file, i) in props.files" :key="file.name">
          <td><v-checkbox v-model="checkList[i]" /></td>
          <td>
            <button
              class="d-flex align-center"
              @click.stop="emits('showPdf', file)"
            >
              <v-icon class="mr-1">mdi-file-search-outline</v-icon>
              <span class="font-weight-bold primary--text">PDF</span>
            </button>
          </td>
          <td>{{ file.name }}</td>
          <td @click="emits('showPdf', file)">
            {{ formatByteToMB(file.size) }} MB
          </td>
          <td>
            <SelectedTagsAutocomplete
              :file-name="file.name"
              :selected-tag-ids="file.tags?.map((tag) => tag.id)"
              :tags="props.tags"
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
import { computed, ref, watch } from 'vue';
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

const props = defineProps<{
  files: FileWithTag[];
  isAllChecked: boolean;
  tags: Tag[];
}>();

const emits = defineEmits<{
  (e: 'showPdf', file: File): void;
  (e: 'updateTags', tags: Tag[], ileName: string): void;
  (e: 'removeTag', tagId: number, ileName: string): void;
  (e: 'checkedFileNames', fileNames: string[]): void;
}>();

const checkList = ref<boolean[]>([...Array(props.files.length).fill(false)]);

const toggleAllCheck = () => {
  checkList.value = checkList.value.map(() => !checkList.value.every((l) => l));
};

const isIndeterminateCheckBox = computed(
  () => !checkList.value.every((l) => l) && checkList.value.some((l) => l)
);

const updateTags = (tags: Tag[], fileName: string) =>
  emits('updateTags', tags, fileName);

watch(
  checkList,
  (newValue) => {
    emits(
      'checkedFileNames',
      props.files.filter((_, i) => newValue[i]).map((f) => f.name)
    );
  },
  { deep: true }
);

watch(
  () => props.isAllChecked,
  () => {
    if (props.isAllChecked) {
      checkList.value = checkList.value.map(() => true);
    }
  }
);
</script>

<style scoped lang="scss">
.files-table {
  td:nth-child(1),
  td:nth-child(2) {
    width: 60px;
  }
  td:nth-child(3) {
    word-break: break-all;
  }
  td:nth-child(4) {
    min-width: 70px;
  }
}
</style>
