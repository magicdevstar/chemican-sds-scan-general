<template>
  <v-menu v-model="isMenuOpen" offset-y :close-on-content-click="false">
    <template #activator="{ on }">
      <v-icon v-on="on">mdi-tag-plus-outline</v-icon>
    </template>
    <v-progress-linear
      v-if="isLoading"
      indeterminate
      color="primary"
      height="4"
    />
    <v-select
      v-if="!isLoading && tags.length"
      ref="selectInput"
      :items="filteredTags"
      item-text="name"
      item-value="id"
      hide-details
      dense
      :label="$t(sharedMessages.searchTags)"
      :no-data-text="$t(sharedMessages.noTagsFound)"
      multiple
      return-object
      class="tag-select"
    >
      <template #prepend-item>
        <v-progress-linear
          v-if="isLoading"
          indeterminate
          color="primary"
          height="4"
        />
        <v-text-field
          v-if="!isLoading && tags.length"
          v-model="searchKeyword"
          prepend-inner-icon="mdi-magnify"
          outlined
          hide-details
          class="mx-4"
          :label="$t(sharedMessages.searchTags)"
          dense
        ></v-text-field>
        <p v-if="!isLoading && !tags.length" class="px-4 text-caption mb-0">
          <i18n :path="sharedMessages.noTagsRegisteredInfo" tag="span">
            <template #registerLink>
              <a :href="tagListUrl" target="_blank">{{
                $t(sharedMessages.tagListLink)
              }}</a>
            </template>
            <template #linebreak>
              <br />
            </template>
          </i18n>
        </p>
      </template>
      <template #item="data">
        <v-list-item @click="updateTempTags(data.item)">
          <v-checkbox
            v-model="data.item.selected"
            dense
            class="my-0 pt-0"
            hide-details
          />
          <TagChip :tag="data.item" is-label />
        </v-list-item>
      </template>
    </v-select>
  </v-menu>
</template>

<script setup lang="ts">
import { computed, nextTick, onBeforeMount, ref, watch } from 'vue';
import { Tag } from '@/interfaces/model/general/tag';
import { useTagComposable } from '@/composables/useTag';
import TagChip from '@/components/TagChip.vue';
import sharedMessages from '@/lib/shared-messages';
import VSelect from 'vuetify/lib/components/VSelect/VSelect';

interface CustomTag extends Tag {
  selected?: boolean;
}

const props = defineProps<{
  fileName: string;
  selectedTagIds?: number[];
  tags?: Tag[];
}>();

const emits = defineEmits<{
  (e: 'updateTags', tags: Tag[], fileName: string): void;
}>();

const { tags: tagsFromComposable, getCompanyTag } = useTagComposable();
const isLoading = ref<boolean>(true);
const isMenuOpen = ref<boolean>(false);
const defaultTags = ref<CustomTag[]>([]);
const selectedTags = ref<CustomTag[]>([]);
const searchKeyword = ref<string>('');
const selectInput = ref<InstanceType<typeof VSelect> | null>(null);

const currentUrl = window.location.href;
const baseUrl = currentUrl.split('#')[0];
const newPath = '#/dashboard/company/tags';
const tagListUrl = `${baseUrl}${newPath}`;

const tags = computed(() => props.tags || tagsFromComposable.value);

const filteredTags = computed(() => {
  const searchedTags = defaultTags.value.filter((tag) =>
    tag.name.toLowerCase().includes(searchKeyword.value.toLowerCase())
  );
  return searchKeyword.value.length ? searchedTags : defaultTags.value;
});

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
    nextTick(() => {
      // メニューが開いたら検索フォームにフォーカスを当てる
      setTimeout(() => {
        if (selectInput.value) {
          selectInput.value.isMenuActive = true;
        }
      }, 50);
    });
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
  if (!props.tags) {
    await getCompanyTag();
  }
  defaultTags.value = tags.value.map((tag) => ({
    ...tag,
    selected: props.selectedTagIds?.includes(tag.id),
  }));
  isLoading.value = false;
});
</script>

<style scoped lang="scss">
/* セレクト本体を非表示 */
.v-menu__content {
  opacity: 0;
}
</style>
