<template>
  <v-card class="mx-auto" max-width="500" :loading="isTagLoading">
    <v-toolbar flat color="transparent">
      <v-icon>mdi-note</v-icon>
      <v-toolbar-title>{{ file.filename }}</v-toolbar-title>
      <v-spacer></v-spacer>

    </v-toolbar>

    <v-container class="py-0">
      <v-row class="align-center">
        <v-col v-for="(tag, i) in file.tags" :key="tag.id" class="shrink">
          <v-chip @click="removeSelection(i)">
            <v-icon color="primary" left>mdi-tag</v-icon>
            {{ tag.name }}
          </v-chip>
        </v-col>
      </v-row>
    </v-container>

    <V-divider></V-divider>

    <v-list>
      <v-card class="mt-1" color="secondary" outlined width="100%" v-if="isTagsLength">
        <div class="text-h7 text-left my-5 mx-3">
          登録されているタグがありません。<br />
          タグの登録は、<a :href="tagListUrl" target="_blank">タグー覧</a>&nbsp;&nbsp;から行うことができます。
        </div>
      </v-card>
      <template v-for="item in tags">
        <v-list-item v-if="!file.tags.some(tag => tag.id === item.id)" :key="item.id" @click="addSelection(item)">
          <v-list-item-avatar>
            <v-icon color="primary">mdi-tag</v-icon>
          </v-list-item-avatar>
          <v-list-item-title>{{ item.name }}</v-list-item-title>
        </v-list-item>
      </template>
    </v-list>

    <v-divider></v-divider>

    <v-card-actions>
      <v-spacer></v-spacer>
      <v-btn color="close" @click.stop="$emit('closebutton')" text>キャンセル</v-btn>
      <v-btn color="purple" text @click.stop="$emit('submitTag', 'submit')">タグを付ける</v-btn>
    </v-card-actions>
  </v-card>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, PropType } from 'vue';
import { useTagComposable } from '@/views/composables/main/general/useTag';
import { CreateCompanySdsRequestUnit } from '@/interfaces/api/general/company';
import { Tag, TagResponse } from '@/interfaces/model/general/tag';

const props = defineProps({
  file: {
    type: Object as PropType<CreateCompanySdsRequestUnit>,
    required: true,
  }
});

const isTagLoading = ref<boolean>(false);
const isTagsLength = ref<boolean>(false)
const { tags, getCompanyTag } = useTagComposable();
const currentUrl = window.location.href;
const baseUrl = currentUrl.split('#')[0];
const newPath = "#/dashboard/company/tags";
const tagListUrl = `${baseUrl}${newPath}`;

const removeSelection = (index: number) => {
  props.file.tags.splice(index, 1)
}

const addSelection = (item: Tag) => {
  if (!props.file.tags.some(tag => tag.id === item.id)) {
    props.file.tags.push({ id: item.id, name: item.name })
  }
}

onMounted(async () => {
  isTagLoading.value = true
  await getCompanyTag();
  isTagLoading.value = false
  isTagsLength.value = !tags.value.length
})
</script>
