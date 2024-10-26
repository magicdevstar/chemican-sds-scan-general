<template>
  <v-menu v-model="isMenuOpen" offset-y :close-on-content-click="false">
    <template #activator="{ on }">
      <v-icon v-on="on">mdi-tag-plus-outline</v-icon>
    </template>
    <v-card width="320px" :class="isLoading ? '' : 'pt-4'">
      <v-progress-linear
        v-if="isLoading"
        indeterminate
        color="primary"
        height="4"
      />
      <v-autocomplete
        v-if="!isLoading && tags.length"
        :items="defaultTags"
        item-text="name"
        item-value="id"
        hide-details
        dense
        outlined
        label="タグを検索"
        prepend-inner-icon="mdi-magnify"
        multiple
        return-object
        class="tag-autocomplete mx-4 mb-4"
      >
        <template #item="data">
          <v-list-item @click="updateTempTags(data.item)">
            <v-checkbox
              v-model="data.item.selected"
              dense
              class="my-0 pt-0"
              hide-details
            />
            <v-chip
              :style="{
                backgroundColor: getTagColor(data.item.color).backgroundColor,
                color: getTagColor(data.item.color).textColor,
                borderRadius: '4px',
              }"
              small
            >
              {{ data.item.name }}
            </v-chip>
          </v-list-item>
        </template>
      </v-autocomplete>
      <div v-if="selectedTags.length" class="px-4">
        <v-chip
          v-for="tag in selectedTags"
          :key="tag.id"
          :style="{
            backgroundColor: getTagColor(tag.color).backgroundColor,
            color: getTagColor(tag.color).textColor,
            borderRadius: '4px',
          }"
          small
          close
          class="mb-4 mr-2"
          @click:close="removeTag(tag.id)"
        >
          {{ tag.name }}
        </v-chip>
      </div>

      <p v-if="!isLoading && !tags.length" class="px-4 text-caption mb-4">
        登録されているタグがありません。<br />
        タグの登録は、<a :href="tagListUrl" target="_blank">タグー覧</a
        >&nbsp;&nbsp;から行うことができます。
      </p>

      <v-divider />
      <div class="d-flex justify-end">
        <v-btn text small class="pt-5 pb-5" @click="closeMenu"
          >キャンセル</v-btn
        >
        <v-btn
          color="primary"
          text
          small
          class="pt-5 pb-5"
          @click.stop="updateFileTags(selectedTags, props.fileName)"
          >タグを{{
            props.selectedTagIds?.length ? '変更する' : '付ける'
          }}</v-btn
        >
      </div>
    </v-card>
  </v-menu>
</template>

<script setup lang="ts">
import { onBeforeMount, ref, watch } from 'vue';
import { Tag } from '@/interfaces/model/general/tag';
import { useTagComposable } from '@/composables/useTag';
import { getTagColor } from '@/lib/tag';

interface CustomTag extends Tag {
  selected?: boolean;
}

const props = defineProps<{
  fileName: string;
  selectedTagIds?: number[];
}>();

const emits = defineEmits<{
  (e: 'updateTags', tags: Tag[], ileName: string): void;
}>();

const isLoading = ref<boolean>(true);
const isMenuOpen = ref<boolean>(false);
const defaultTags = ref<CustomTag[]>([]);
const selectedTags = ref<CustomTag[]>([]);

const currentUrl = window.location.href;
const baseUrl = currentUrl.split('#')[0];
const newPath = '#/dashboard/company/tags';
const tagListUrl = `${baseUrl}${newPath}`;

const { tags, getCompanyTag } = useTagComposable();

const updateFileTags = (tags: CustomTag[], fileName: string) => {
  /** selectedを除外し正規化してアップデートする */
  const normalizationTags: Tag[] = tags.map((tag) => {
    /* eslint-disable @typescript-eslint/no-unused-vars */
    const { selected, ...rest } = tag;
    return rest;
  });
  emits('updateTags', normalizationTags, fileName);
  defaultTags.value = defaultTags.value.map((defaultTag) => ({
    ...defaultTag,
    selected: tags.some((tag) => tag.id === defaultTag.id),
  }));
  isMenuOpen.value = false;
};

const updateTempTags = (tag: Tag) => {
  if (selectedTags.value.some((selectedTag) => selectedTag.id === tag.id)) {
    removeTag(tag.id);
  } else {
    selectedTags.value = [...selectedTags.value, tag];
    defaultTags.value = defaultTags.value.map((defaultTag) =>
      defaultTag.id === tag.id ? { ...defaultTag, selected: true } : defaultTag
    );
  }
};

const removeTag = (tagId: number) => {
  selectedTags.value = selectedTags.value.filter((tag) => tag.id !== tagId);
  defaultTags.value = defaultTags.value.map((defaultTag) =>
    defaultTag.id === tagId ? { ...defaultTag, selected: false } : defaultTag
  );
};

const closeMenu = () => (isMenuOpen.value = false);

watch(isMenuOpen, (isOpen) => {
  if (isOpen) {
    selectedTags.value = tags.value.filter((tag) =>
      props.selectedTagIds?.includes(tag.id)
    );
    defaultTags.value = tags.value.map((tag) => ({
      ...tag,
      selected: props.selectedTagIds?.includes(tag.id),
    }));
  }
});

onBeforeMount(async () => {
  await getCompanyTag();
  isLoading.value = false;
});
</script>

<style scoped lang="scss">
/* autocomplete内の選択値を非表示 */
.tag-autocomplete {
  ::v-deep {
    .v-select__selection,
    .v-list-item--disabled {
      display: none !important;
    }
  }
}
</style>
