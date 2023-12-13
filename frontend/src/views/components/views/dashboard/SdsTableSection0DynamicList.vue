<template>
  <div>
    <v-data-table
      :headers="headerSection0"
      :items="dynamicLists"
      :items-per-page="dynamicLists.length"
      hide-default-footer
      no-data-text="データが登録されていません"
      class="pa-5"
    >
      <template v-slot:item.name="{ item }">
        <span class="dynamic-list-name">
          <a :href="`/#/dashboard/dynamic/list/${item.id}`" target="_blank">{{
            item.name
          }}</a>
        </span>
      </template>
      <template v-slot:item.judgement="{ item }">
        <div v-if="includesJudge(item)">
          <v-chip small color="#D9F2EA"
            ><span class="primary--text font-weight-bold">該当</span></v-chip
          >
        </div>
        <div v-else>
          <v-chip small class="font-weight-bold"><span>非該当</span></v-chip>
        </div>
      </template>
      <template v-slot:item.cause="{ item }">
        <div>
          <span class="text-caption">{{ findCause(item) }}</span>
        </div>
      </template>
      <template v-slot:item.note="{ item }">
        <div>
          <span class="text-caption">{{ findNote(item) }}</span>
        </div>
      </template>
      <template v-slot:item.action="{ item, index }" v-if="isEditing">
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
    <template>
      <v-dialog
        v-model="modalDynamicListResultNote"
        hide-overlay
        persistent
        width="550"
      >
        <v-card color="primary" dark>
          <v-card-text class="pt-5">
            <div>チェックリストのメモを更新します。</div>
            <v-textarea
              v-model="dynamicListResult.note"
              rows="2"
              label="メモ"
            />
          </v-card-text>
          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn text color="white" @click="editDynamicListResult"
              >変更する</v-btn
            >
            <v-btn
              text
              color="white"
              @click="
                closeEditDynamicListResultNoteModal();
                resetDynamicListResult();
              "
            >
              キャンセルする</v-btn
            >
          </v-card-actions>
        </v-card>
      </v-dialog>
    </template>
    <template>
      <v-dialog
        v-model="modalAddDynamicList"
        hide-overlay
        persistent
        width="550"
      >
        <v-card color="primary" dark>
          <v-card-text class="pt-5">
            <div>チェックリストへ追加しますか？</div>
            <div>対象：{{ dynamicLists[dynamicListIndex].name }}</div>
          </v-card-text>
          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn text color="white" @click="addDynamicListResult"
              >追加する</v-btn
            >
            <v-btn text color="white" @click="closeAddDynamicListModal">
              キャンセルする</v-btn
            >
          </v-card-actions>
        </v-card>
      </v-dialog>
    </template>
    <template>
      <v-dialog
        v-model="modalDeleteDynamicList"
        hide-overlay
        persistent
        width="550"
      >
        <v-card color="red" dark>
          <v-card-text class="pt-5">
            <div>チェックリストから削除しますか？</div>
            <div>対象：{{ dynamicLists[dynamicListIndex].name }}</div>
          </v-card-text>
          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn text color="white" @click="deleteDynamicListResult"
              >削除する</v-btn
            >
            <v-btn text color="white" @click="closeDeleteDynamicListModal">
              キャンセルする</v-btn
            >
          </v-card-actions>
        </v-card>
      </v-dialog>
    </template>
  </div>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { reactive, onMounted, PropType, ref, onUpdated, computed } from 'vue';

import { SdsDynamicListResult } from '@/interfaces/model/general/sds';
import { DynamicList } from '@/interfaces/api/general/dynamicList';
import { FormItem } from '@/interfaces/lib/model';
import { SourceTypeId } from '@/lib/enum';

const props = defineProps({
  sdsId: {
    type: String,
    required: true,
    defalt: '',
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
  { text: '名前', value: 'name', sortable: false, width: '55%' },
  { text: '該非', value: 'judgement', sortable: false, width: '5%' },
  { text: '要因', value: 'cause', sortable: false, width: '25%' },
  { text: 'メモ', value: 'note', sortable: false, width: '15%' },
  { text: '', value: 'action', sortable: false, width: '5%' },
];

const form = ref<any | null>(null);
const dynamicListIndex = ref<number>(0);
const dynamicListResult = ref<SdsDynamicListResult>({});

const isValidEditDynamicList = ref<boolean>(false);
const isValidAddDynamicList = ref<boolean>(false);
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
    dynamicListResult.value = structuredClone(result);
  }
};

const resetDynamicListResult = (): void => {
  dynamicListResult.value = {};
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

const editDynamicListResult = (): void => {
  emits(
    'editDynamicListResult',
    props.sdsId,
    dynamicListId.value,
    dynamicListResult.value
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
  if (result) {
    return result.cause;
  }
  return '-';
};

const findNote = (dynamicList): string => {
  const result = props.dynamicListResult.find(
    (item) => item.dynamic_list_id === dynamicList.id
  );
  if (result) {
    return result.note;
  }
  return '-';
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
