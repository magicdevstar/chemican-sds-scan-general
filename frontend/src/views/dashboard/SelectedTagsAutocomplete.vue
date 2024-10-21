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
        v-model="selectTagsResponse"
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
        hide-selected
      />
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
          @click.stop="updateTags(selectedTags, props.fileName)"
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
  disabled?: boolean;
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
const selectTagsResponse = ref<Tag[]>([]);
const selectedTags = ref<Tag[]>([]);

const currentUrl = window.location.href;
const baseUrl = currentUrl.split('#')[0];
const newPath = '#/dashboard/company/tags';
const tagListUrl = `${baseUrl}${newPath}`;

const { tags, getCompanyTag } = useTagComposable();

const updateTags = (tags: CustomTag[], fileName: string) => {
  /** disabledを除外してemitする */
  const normalizationTags: Tag[] = tags.map((tag) => {
    /* eslint-disable @typescript-eslint/no-unused-vars */
    const { disabled, ...rest } = tag;
    return rest;
  });
  emits('updateTags', normalizationTags, fileName);
  defaultTags.value = defaultTags.value.map((tag) => ({
    ...tag,
    disabled: tags.some((selectedTag) => selectedTag.id === tag.id),
  }));
  isMenuOpen.value = false;
};
const removeTag = (tagId: number) => {
  const filteredTags = selectedTags.value.filter((tag) => tag.id !== tagId);
  selectedTags.value = filteredTags;
};
const closeMenu = () => (isMenuOpen.value = false);

watch(isMenuOpen, (isOpen) => {
  if (!isOpen) {
    selectTagsResponse.value = [];
  }
});

watch(selectTagsResponse, (newTags) => {
  selectedTags.value = [
    ...newTags,
    ...defaultTags.value.filter((tag) => tag.disabled),
  ];
});

onBeforeMount(async () => {
  await getCompanyTag();
  defaultTags.value = tags.value.map((tag) => ({
    ...tag,
    disabled: props.selectedTagIds?.includes(tag.id),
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

/* 選択済みタグを非表示 */
.v-menu__content {
  .v-select-list {
    ::v-deep {
      .v-list-item--disabled {
        display: none !important;
      }
    }
  }
}
</style>
