<template>
  <v-menu v-model="isMenuOpen" offset-y :close-on-content-click="false">
    <template #activator="{ on }">
      <v-icon v-on="on">mdi-tag-plus-outline</v-icon>
    </template>
    <v-card width="320px" :class="`pb-4${isLoading ? '' : ' pt-4'}`">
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
        :label="$t(m.searchTags)"
        prepend-inner-icon="mdi-magnify"
        multiple
        return-object
        class="tag-autocomplete mx-4"
      >
        <template #item="data">
          <v-list-item @click="updateTempTags(data.item)">
            <v-checkbox
              v-model="data.item.selected"
              dense
              class="my-0 pt-0"
              hide-details
            />
            <TagChip :tag="data.item" />
          </v-list-item>
        </template>
      </v-autocomplete>

      <p v-if="!isLoading && !tags.length" class="px-4 text-caption mb-0">
        {{ $t(m.noTagsMessage) }}<br />
        {{ $t(m.registerTagsMessage) }}
        <a :href="tagListUrl" target="_blank">{{
          $t(sharedMessages.tagListLink)
        }}</a>
      </p>
    </v-card>
  </v-menu>
</template>

<script setup lang="ts">
import { onBeforeMount, ref, watch } from 'vue';
import { Tag } from '@/interfaces/model/general/tag';
import { useTagComposable } from '@/composables/useTag';
import TagChip from '@/components/TagChip.vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  searchTags: 'タグを検索',
  noTagsMessage: '登録されているタグがありません。',
  registerTagsMessage: 'タグの登録は、',
});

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

watch(isMenuOpen, (isOpen) => {
  if (isOpen) {
    selectedTags.value = tags.value.filter((tag) =>
      props.selectedTagIds?.includes(tag.id)
    );
    defaultTags.value = tags.value.map((tag) => ({
      ...tag,
      selected: props.selectedTagIds?.includes(tag.id),
    }));
  } else {
    /** selectedを除外し正規化してアップデートする */
    const normalizationTags: Tag[] = selectedTags.value.map((tag) => {
      /* eslint-disable @typescript-eslint/no-unused-vars */
      const { selected, ...rest } = tag;
      return rest;
    });
    emits('updateTags', normalizationTags, props.fileName);
  }
});

onBeforeMount(async () => {
  await getCompanyTag();
  defaultTags.value = tags.value.map((tag) => ({
    ...tag,
    selected: props.selectedTagIds?.includes(tag.id),
  }));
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
