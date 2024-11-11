<template>
  <v-simple-table class="table-content">
    <thead>
      <tr>
        <th class="text-left">{{ $t(sharedMessages.tagName) }}</th>
        <th class="text-left"></th>
      </tr>
    </thead>
    <tbody class="align-center">
      <tr v-for="(tag, index) in tags" :key="index">
        <td>
          <v-icon color="primary" small> mdi-tag </v-icon>
          <v-chip
            :style="{
              backgroundColor: `rgba(${chipColor(tag.color)}, 0.24)`,
              color: `rgba(${chipColor(tag.color)}, 1)`,
            }"
          >
            {{ tag.name }}
          </v-chip>
        </td>
        <td>
          <div class="d-flex align-center justify-end">
            <v-dialog
              :value="tag.editorDialog"
              width="500"
              :retain-focus="false"
            >
              <template #activator="dialogEditor">
                <v-tooltip bottom>
                  <template #activator="tooltipEditor">
                    <v-btn
                      :disabled="!hasPermission(P.TAG_EDIT)"
                      class="ma-2"
                      icon
                      x-small
                      color="primary"
                      v-bind="{
                        ...tooltipEditor.attrs,
                        ...dialogEditor.attrs,
                      }"
                      v-on="{ ...tooltipEditor.on, ...dialogEditor.on }"
                      @click="openUpdateDialog(index)"
                    >
                      <v-icon>mdi-square-edit-outline</v-icon>
                    </v-btn>
                  </template>
                  <span>{{ $t(m.editTag) }}</span>
                </v-tooltip>
              </template>
              <v-card>
                <v-card-title class="text-h5 lighten-2">
                  {{ $t(sharedMessages.updateTag) }}
                </v-card-title>
                <v-divider></v-divider>
                <v-card-text>
                  <div class="tag-display">
                    <v-chip
                      :style="{
                        backgroundColor: `rgba(${chipColor(
                          selectedColor
                        )}, 0.24)`,
                        color: `rgba(${chipColor(selectedColor)}, 1)`,
                      }"
                    >
                      {{ editTagName }}
                    </v-chip>
                  </div>
                  <v-text-field
                    v-model="editTagName"
                    :rules="[required]"
                    :label="$t(sharedMessages.tagName)"
                    type="text"
                  />
                  <div>
                    <span>{{ $t(sharedMessages.color) }}</span>
                    <v-row>
                      <v-col
                        v-for="(color, cIndex) in colors"
                        :key="color"
                        class="d-flex justify-center"
                      >
                        <v-btn
                          :style="{ backgroundColor: color }"
                          class="color-btn"
                          @click="selectColor(cIndex + 1)"
                        ></v-btn>
                      </v-col>
                    </v-row>
                  </div>
                </v-card-text>
                <v-card-actions>
                  <v-spacer></v-spacer>
                  <v-btn color="cancel" text @click="closeUpdateDialog(index)">
                    {{ $t(sharedMessages.cancel) }}
                  </v-btn>
                  <v-btn
                    color="primary"
                    text
                    :disabled="!editTagName"
                    @click="submitUpdate(tag.id, index)"
                  >
                    {{ $t(sharedMessages.update) }}
                  </v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
            <v-dialog
              :value="tag.deleteDialog"
              width="500"
              :retain-focus="false"
            >
              <template #activator="dialogActivator">
                <v-tooltip bottom>
                  <template #activator="tooltipActivator">
                    <v-btn
                      :disabled="!hasPermission(P.TAG_DELETE)"
                      class="ma-2"
                      icon
                      x-small
                      color="error"
                      v-bind="{
                        ...tooltipActivator.attrs,
                        ...dialogActivator.attrs,
                      }"
                      v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                      @click="openDelteDialog(index)"
                    >
                      <v-icon>mdi-delete</v-icon>
                    </v-btn>
                  </template>
                  <span>{{ $t(sharedMessages.deleteTag) }}</span>
                </v-tooltip>
              </template>

              <v-card>
                <v-card-title class="text-h5 lighten-2">
                  {{ $t(m.confirmDeleteTag) }}
                </v-card-title>
                <v-card-text>
                  {{ $t(sharedMessages.operationIrreversible) }}
                </v-card-text>
                <v-card-actions>
                  <v-btn
                    color="error"
                    text
                    @click="() => deleteCompanyTag(tag.id)"
                  >
                    {{ $t(sharedMessages.delete) }}
                  </v-btn>
                  <v-spacer></v-spacer>
                  <v-btn color="primary" text @click="closeDeleteDialog(index)">
                    {{ $t(sharedMessages.cancel) }}
                  </v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
          </div>
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { required } from '@/lib/rule';
import { defineMessages } from '@/lib/i18n';

import { usePermissionComposable } from '@/composables/usePermission';
import { Tag } from '@/interfaces/model/general/tag';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  editTag: 'このタグを編集します。',
  updateTag: 'タグを更新する',
  deleteTag: 'このタグを削除します',
  confirmDeleteTag: 'タグを削除しますか?',
});

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const props = defineProps<{ tags: Tag[] }>();

const editTagName = ref('');
const selectedColor = ref(0);

const selectColor = (index: number): void => {
  selectedColor.value = index;
};

const colors = [
  '#F44336',
  '#E91E63',
  '#9C27B0',
  '#673AB7',
  '#3F51B5',
  '#1976D2',
  '#0288D1',
  '#00838F',
  '#00796B',
  '#2E7D32',
  '#689F38',
  '#AFB42B',
  '#FDD835',
  '#FFB300',
  '#F57C00',
  '#FF5722',
  '#795548',
  '#607D8B',
];

const emits = defineEmits<{
  (e: 'updateCompanyTag', id: number, name: string, color: number): void;
  (e: 'deleteCompanyTag', id: number): void;
  (e: 'update:tags', tags: Array<Tag>): void;
}>();

const openUpdateDialog = (index: number): void => {
  const tag = props.tags[index];
  editTagName.value = tag.name;

  const newTags = [...props.tags];
  newTags[index].editorDialog = true;

  selectedColor.value = tag.color;

  emits('update:tags', newTags);
};

const closeUpdateDialog = (index: number): void => {
  const newTags = [...props.tags];
  newTags[index].editorDialog = false;

  emits('update:tags', newTags);
};

const openDelteDialog = (index: number): void => {
  const newTags = [...props.tags];
  newTags[index].deleteDialog = true;

  emits('update:tags', newTags);
};

const closeDeleteDialog = (index: number): void => {
  const newTags = [...props.tags];
  newTags[index].deleteDialog = false;

  emits('update:tags', newTags);
};

const deleteCompanyTag = (id: number): void => {
  emits('deleteCompanyTag', id);
};

const submitUpdate = (id, index) => {
  emits('updateCompanyTag', id, editTagName.value, selectedColor.value);
  closeUpdateDialog(index);
};

const chipColor = (colorCode: number): string => {
  switch (colorCode) {
    case 1:
      return '244,67,54';
    case 2:
      return '233,30,99';
    case 3:
      return '156,39,176';
    case 4:
      return '103,58,183';
    case 5:
      return '63,81,181';
    case 6:
      return '25,118,210';
    case 7:
      return '2,136,209';
    case 8:
      return '0,131,143';
    case 9:
      return '0,121,107';
    case 10:
      return '46,125,50';
    case 11:
      return '104,159,56';
    case 12:
      return '175,180,43';
    case 13:
      return '253,216,53';
    case 14:
      return '255,179,0';
    case 15:
      return '245,124,0';
    case 16:
      return '255,87,34';
    case 17:
      return '121,85,72';
    case 18:
      return '96,125,139';
    default:
      return '0,150,136';
  }
};
</script>

<style scoped>
.color-btn {
  width: 20px !important;
  height: 20px !important;
  min-width: 20px !important;
  border-radius: 4px !important; /* Remove border radius to make them square */
  margin: 0px !important;
  padding: 0px !important;
  box-shadow: 0px 2px 2px rgba(0, 0, 0, 0.2) !important; /* Add shadow for better appearance */
}

.tag-display {
  display: flex;
  margin: 16px;
}
</style>
