<template>
  <div>
    <span v-if="!props.isHideTitle" class="subtitle-2">{{
      $t(sharedMessages.tag)
    }}</span>
    <v-select
      ref="selectInput"
      :items="filteredTags"
      item-text="name"
      item-value="id"
      hide-details
      :label="$t(sharedMessages.selectPlease)"
      :no-data-text="props.noDataText || $t(m.noDataFound)"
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
        <v-list-item
          :class="{ 'grey lighten-3': !canEditSds }"
          @click="canEditSds && updateTags(data.item)"
        >
          <v-checkbox
            v-model="data.item.selected"
            dense
            class="my-0 pt-0"
            hide-details
            :disabled="!canEditSds"
            @click.stop
          />
          <TagChip :tag="data.item" is-label />
        </v-list-item>
      </template>
    </v-select>
    <TagChip
      v-for="tag in selectedTags"
      :key="tag.id"
      :tag="tag"
      add-class="mt-2 mr-2"
      is-label
      @closeEvent="canEditSds && updateTags(tag)"
    />
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue';
import { Tag } from '@/interfaces/model/general/tag';
import { useTagComposable } from '@/composables/useTag';
import { usePermissionComposable } from '@/composables/usePermission';
import TagChip from '@/components/TagChip.vue';
import VSelect from 'vuetify/lib/components/VSelect/VSelect';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  noDataFound: 'タグが見つかりませんでした。',
});

interface CustomTag extends Tag {
  selected?: boolean;
}

const props = defineProps<{
  selectedTagIds?: number[];
  noDataText?: string;
  isReturnTagObject?: boolean;
  isHideTitle?: boolean;
  disabled?: boolean;
  sdsDepartments?: { uuid: string }[];
}>();

const emits = defineEmits<{
  <T extends boolean>(
    e: 'updateTags',
    tagId: T extends true ? Tag[] : number[]
  ): void;
}>();

const isLoading = ref<boolean>(true);
const defaultTags = ref<CustomTag[]>([]);
const selectedTags = ref<CustomTag[]>([]);
const searchKeyword = ref<string>('');
const selectInput = ref<InstanceType<typeof VSelect> | null>(null);
const updateSelectedTagIds = ref<number[]>([]);

const currentUrl = window.location.href;
const baseUrl = currentUrl.split('#')[0];
const newPath = '#/dashboard/company/tags';
const tagListUrl = `${baseUrl}${newPath}`;

const { tags, getCompanyTag } = useTagComposable();
const { hasPermission, hasSdsEditPermission, PERMISSIONS } =
  usePermissionComposable();

const canEditSds = computed(() => {
  if (props.disabled) return false;

  if (!props.sdsDepartments) {
    return (
      hasPermission(PERMISSIONS.SDS_EDIT_OWN_DEPARTMENT) ||
      hasPermission(PERMISSIONS.SDS_EDIT_OTHER_DEPARTMENT)
    );
  }

  return hasSdsEditPermission(props.sdsDepartments);
});

const filteredTags = computed(() => {
  const searchedTags = defaultTags.value.filter((tag) =>
    tag.name.toLowerCase().includes(searchKeyword.value.toLowerCase())
  );
  return searchKeyword.value.length ? searchedTags : defaultTags.value;
});

const updateTags = (tag: Tag) => {
  if (!canEditSds.value) return;

  if (selectedTags.value.some((selectedTag) => selectedTag.id === tag.id)) {
    selectedTags.value = selectedTags.value.filter(
      (selectTag) => selectTag.id !== tag.id
    );
    defaultTags.value = defaultTags.value.map((defaultTag) =>
      defaultTag.id === tag.id ? { ...defaultTag, selected: false } : defaultTag
    );
  } else {
    selectedTags.value = [...selectedTags.value, tag];
    defaultTags.value = defaultTags.value.map((defaultTag) =>
      defaultTag.id === tag.id ? { ...defaultTag, selected: true } : defaultTag
    );
  }
  updateSelectedTagIds.value = selectedTags.value.map((tag) => tag.id);
  props.isReturnTagObject
    ? emits('updateTags', selectedTags.value)
    : emits('updateTags', updateSelectedTagIds.value);
};

const externalOperationSelectedTags = () => {
  selectedTags.value = tags.value.filter((tag) =>
    props.selectedTagIds?.includes(tag.id)
  );
  defaultTags.value = tags.value.map((tag) => ({
    ...tag,
    selected: props.selectedTagIds?.includes(tag.id),
  }));
};

watch(
  () => props.selectedTagIds,
  (tagIds) => {
    if (tagIds?.length) {
      externalOperationSelectedTags();
    } else {
      selectedTags.value = [];
      defaultTags.value = tags.value;
    }
  }
);

onMounted(async () => {
  await getCompanyTag();
  externalOperationSelectedTags();
  isLoading.value = false;
});
</script>
