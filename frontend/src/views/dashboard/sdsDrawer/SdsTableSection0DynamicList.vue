<template>
  <div>
    <v-data-table
      :headers="headerSection0"
      :items="dynamicLists"
      :items-per-page="dynamicLists.length"
      hide-default-footer
      :no-data-text="$t(sharedMessages.noDataText)"
      class="pa-5"
    >
      <template #[`item.name`]="{ item }">
        <span class="dynamic-list-name">
          <a :href="`/#/dashboard/dynamic/list/${item.id}`" target="_blank">{{
            item.name
          }}</a>
        </span>
      </template>
      <template #[`item.judgement`]="{ item }">
        <div v-if="includesJudge(item)">
          <v-chip small color="#D9F2EA"
            ><span class="primary--text font-weight-bold">{{
              $t(sharedMessages.match)
            }}</span></v-chip
          >
        </div>
        <div v-else>
          <v-chip small class="font-weight-bold"
            ><span>{{ $t(sharedMessages.noMatch) }}</span></v-chip
          >
        </div>
      </template>
      <template #[`item.cause`]="{ item }">
        <div>
          <span class="text-caption">{{ findCause(item) }}</span>
        </div>
      </template>
      <template #[`item.note`]="{ item }">
        <div>
          <span class="text-caption">{{ findNote(item) }}</span>
        </div>
      </template>
      <template v-if="isEditing" #[`item.action`]="{ item, index }">
        <div style="cursor: pointer">
          <div
            v-if="includesJudge(item)"
            @click="
              openEditDynamicListResultNoteModal(index);
              setDynamicListResult(index);
            "
          >
            <v-icon class="primary--text">mdi-pencil</v-icon>
          </div>
          <div
            v-if="includesAndManualJudge(item)"
            @click="openDeleteDynamicListModal(index)"
          >
            <v-icon class="red--text">mdi-tag-minus-outline</v-icon>
          </div>
          <div
            v-if="!includesJudge(item)"
            @click="openAddDynamicListModal(index)"
          >
            <v-icon class="primary--text">mdi-tag-plus-outline</v-icon>
          </div>
        </div>
      </template>
    </v-data-table>
    <v-dialog
      v-model="modalDynamicListResultNote"
      hide-overlay
      persistent
      width="550"
    >
      <v-card color="primary" dark>
        <v-card-text class="pt-5">
          <div>{{ $t(m.updateNote) }}</div>
          <v-textarea
            v-model="dynamicListResultNote.note"
            rows="2"
            :label="$t(sharedMessages.note)"
          />
        </v-card-text>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn text color="white" @click="editDynamicListResultNote">{{
            $t(sharedMessages.change)
          }}</v-btn>
          <v-btn
            text
            color="white"
            @click="
              closeEditDynamicListResultNoteModal();
              resetDynamicListResult();
            "
          >
            {{ $t(sharedMessages.cancel) }}</v-btn
          >
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-model="modalAddDynamicList" hide-overlay persistent width="550">
      <v-card color="primary" dark>
        <v-card-text class="pt-5">
          <div>{{ $t(m.addToList) }}</div>
          <div>
            {{ $t(m.target) }}：{{ dynamicLists[dynamicListIndex]?.name }}
          </div>
        </v-card-text>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn text color="white" @click="addDynamicListResult">{{
            $t(sharedMessages.add)
          }}</v-btn>
          <v-btn text color="white" @click="closeAddDynamicListModal">
            {{ $t(sharedMessages.cancel) }}</v-btn
          >
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-model="modalDeleteDynamicList"
      hide-overlay
      persistent
      width="550"
    >
      <v-card color="red" dark>
        <v-card-text class="pt-5">
          <div>{{ $t(m.removeFromList) }}</div>
          <div>
            {{ $t(m.target) }}：{{ dynamicLists[dynamicListIndex]?.name }}
          </div>
        </v-card-text>
        <v-card-actions>
          <v-spacer></v-spacer>
          <v-btn text color="white" @click="deleteDynamicListResult">{{
            $t(sharedMessages.delete)
          }}</v-btn>
          <v-btn text color="white" @click="closeDeleteDynamicListModal">
            {{ $t(sharedMessages.cancel) }}</v-btn
          >
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref, onUpdated, computed, PropType } from 'vue';
import { SdsDynamicListResult } from '@/interfaces/model/general/sds';
import { DynamicList } from '@/interfaces/api/general/dynamicList';
import { SourceTypeId } from '@/lib/enum';
import { VForm } from 'vuetify/lib/components';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  updateNote: 'チェックリストのメモを更新します。',
  addToList: 'チェックリストへ追加しますか？',
  target: '対象',
  removeFromList: 'チェックリストから削除しますか？',
  judgement: '該非',
});

const props = defineProps({
  sdsId: {
    type: String,
    required: true,
    default: '',
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
  dynamicLists: {
    type: Array as PropType<Array<DynamicList>>,
    required: true,
    default: () => [],
  },
  dynamicListResult: {
    type: Array as PropType<Array<SdsDynamicListResult>>,
    required: true,
    default: () => [],
  },
});

const headerSection0 = [
  {
    text: $t(sharedMessages.name),
    value: 'name',
    sortable: false,
    width: '55%',
  },
  { text: $t(m.judgement), value: 'judgement', sortable: false, width: '5%' },
  {
    text: $t(sharedMessages.cause),
    value: 'cause',
    sortable: false,
    width: '25%',
  },
  {
    text: $t(sharedMessages.note),
    value: 'note',
    sortable: false,
    width: '15%',
  },
  { text: '', value: 'action', sortable: false, width: '5%' },
];

const form = ref<InstanceType<typeof VForm> | null>(null);
const dynamicListIndex = ref<number>(0);
const dynamicListResultNote = ref<SdsDynamicListResult>({});
const modalDynamicListResultNote = ref<boolean>(false);
const modalAddDynamicList = ref<boolean>(false);
const modalDeleteDynamicList = ref<boolean>(false);

const dynamicListId = computed(() => {
  if (props.dynamicLists.length === 0) {
    return 0;
  }
  return props.dynamicLists[dynamicListIndex.value].id;
});

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (
    e: 'editDynamicListResult',
    sdsId: string,
    dynamicListId: number,
    dynamicListResult: SdsDynamicListResult
  ): void;
  (e: 'addDynamicListResult', sdsId: string, dynamicListId: number): void;
  (e: 'deleteDynamicListResult', sdsId: string, dynamicListId: number): void;
}>();

const setDynamicListResult = (index): void => {
  const result = props.dynamicListResult.find(
    (item) => item.dynamic_list_id === props.dynamicLists[index].id
  );
  if (result) {
    dynamicListResultNote.value = structuredClone(result);
  }
};

const resetDynamicListResult = (): void => {
  dynamicListResultNote.value = {};
};

const openAddDynamicListModal = (index): void => {
  modalAddDynamicList.value = true;
  dynamicListIndex.value = index;
};

const openEditDynamicListResultNoteModal = (index): void => {
  modalDynamicListResultNote.value = true;
  dynamicListIndex.value = index;
};

const closeEditDynamicListResultNoteModal = (): void => {
  modalDynamicListResultNote.value = false;
};

const openDeleteDynamicListModal = (index): void => {
  modalDeleteDynamicList.value = true;
  dynamicListIndex.value = index;
};

const closeAddDynamicListModal = (): void => {
  modalAddDynamicList.value = false;
};

const closeDeleteDynamicListModal = (): void => {
  modalDeleteDynamicList.value = false;
};

const editDynamicListResultNote = (): void => {
  updateNoteInline(dynamicListId.value, dynamicListResultNote.value.note);
  emits(
    'editDynamicListResult',
    props.sdsId,
    dynamicListId.value,
    dynamicListResultNote.value
  );
  closeEditDynamicListResultNoteModal();
};

const addDynamicListResult = (): void => {
  emits('addDynamicListResult', props.sdsId, dynamicListId.value);
  closeAddDynamicListModal();
};

const deleteDynamicListResult = (): void => {
  emits('deleteDynamicListResult', props.sdsId, dynamicListId.value);
  closeDeleteDynamicListModal();
};

const includesJudge = (dynamicList): boolean => {
  return props.dynamicListResult
    .map((item) => item.dynamic_list_id)
    .includes(dynamicList.id);
};

const includesAndManualJudge = (dynamicList): boolean => {
  return props.dynamicListResult
    .filter((item) => item.source === SourceTypeId.USER.value)
    .map((item) => item.dynamic_list_id)
    .includes(dynamicList.id);
};

const findCause = (dynamicList): string => {
  const result = props.dynamicListResult.find(
    (item) => item.dynamic_list_id === dynamicList.id
  );
  if (result?.cause) {
    return result.cause;
  }
  return '-';
};

const findNote = (dynamicList): string => {
  const result = props.dynamicListResult.find(
    (item) => item.dynamic_list_id === dynamicList.id
  );
  if (result?.note) {
    return result.note;
  }
  return '-';
};

const updateNoteInline = (dynamicListId: number, newNote: string) => {
  const target = props.dynamicListResult.find(
    (item) => item.dynamic_list_id === dynamicListId
  );
  if (target) {
    target.note = newNote;
  }
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});

onUpdated((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>

<style scoped lang="scss">
.dynamic-list-name a {
  color: #000000;
  text-decoration: none;
  font-weight: bold;
}
</style>
