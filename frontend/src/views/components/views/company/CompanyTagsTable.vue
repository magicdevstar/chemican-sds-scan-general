<template>
  <v-simple-table class="table-content">
    <thead>
      <tr>
        <th class="text-left">タグ名</th>
        <th class="text-left"></th>
      </tr>
    </thead>
    <tbody class="align-center">
      <tr v-for="(tag, index) in tags" :key="index">
        <td>
            <template>
              <v-icon color="primary" small>
                mdi-tag
              </v-icon>
            </template>
          {{ `${tag.name}` }}
        </td>
        <td>
          <div class="d-flex align-center justify-end">
            <v-dialog
              :value="tag.editorDialog"
              width="500"
              :retain-focus="false"
            >
            <template v-slot:activator="dialogEditor">
                <v-tooltip bottom>
                  <template v-slot:activator="tooltipEditor">
                    <v-btn
                      :disabled="!hasPermission(P.TAG_EDIT)"
                      class="ma-2"
                      icon
                      x-small
                      color="primary"
                      v-on="{ ...tooltipEditor.on, ...dialogEditor.on }"
                      @click="openUpdateDialog(index)"
                      v-bind="{
                        ...tooltipEditor.attrs,
                        ...dialogEditor.attrs,
                      }"
                    >
                      <v-icon>mdi-square-edit-outline</v-icon>
                    </v-btn>
                  </template>
                  <span>このタグを編集します。</span>
                </v-tooltip>
              </template>
              <v-card>
                <v-card-title class="text-h5 lighten-2">
                  タグを更新する
                </v-card-title>

                <v-divider></v-divider>
                <v-card-actions>
                  <v-spacer></v-spacer>
                  <v-text-field
                    v-model="editTagName"
                    :rules="[required]"
                    label="タグ名"
                    type="text"
                  />
                  <v-btn
                    color="cancel"
                    text
                    @click="closeUpdateDialog(index)"
                  >
                    キャンセル
                  </v-btn>
                  <v-btn
                    color="primary"
                    text
                    @click="submitUpdate(tag.id, index)"
                  >
                    アップデート
                  </v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
            <v-dialog
              :value="tag.deleteDialog"
              width="500"
              :retain-focus="false"
            >
              <template v-slot:activator="dialogActivator">
                <v-tooltip bottom>
                  <template v-slot:activator="tooltipActivator">
                    <v-btn
                      :disabled="!hasPermission(P.TAG_DELETE)"
                      class="ma-2"
                      icon
                      x-small
                      color="error"
                      v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                      @click="openDelteDialog(index)"
                      v-bind="{
                        ...tooltipActivator.attrs,
                        ...dialogActivator.attrs,
                      }"
                    >
                      <v-icon>mdi-delete</v-icon>
                    </v-btn>
                  </template>
                  <span>このタグを削除します</span>
                </v-tooltip>
              </template>

              <v-card>
                <v-card-title class="text-h5 lighten-2">
                  タグを削除しますか?
                </v-card-title>
                <v-card-text> この操作は取り消すことができません </v-card-text>
                <v-card-actions>
                  <v-btn
                    color="error"
                    text
                    @click="() => deleteCompanyTag(tag.id)"
                  >
                    削除する
                  </v-btn>
                  <v-spacer></v-spacer>
                  <v-btn color="primary" text @click="closeDeleteDialog(index)">
                    キャンセル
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
import { PropType, ref } from 'vue';
import { required } from '@/lib/rule';

import { usePermissionComposable } from '@/views/composables/main/general/usePermission';
import { Tag } from '@/interfaces/model/general/tag';

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const props = defineProps({
  tags: {
    type: Array as PropType<Array<Tag>>,
    default: () => [],
    required: true,
  },
});

const editTagName = ref('');

const emits = defineEmits<{
  (e: 'updateCompanyTag', id: number, name: string): void;
  (e: 'deleteCompanyTag', id: number): void;
  (e: 'update:tags', tags: Array<Tag>): void;
}>();

const openUpdateDialog = (index: number): void => {
  const tag = props.tags[index];
  editTagName.value = tag.name;

  const newTags = [...props.tags];
  newTags[index].editorDialog = true;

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

const updateCompanyTag = (id: number, name: string): void => {
  emits('updateCompanyTag', id, name)
}

const submitUpdate = (id, index) => {
  emits('updateCompanyTag', id, editTagName.value);
  closeUpdateDialog(index);
}

</script>
