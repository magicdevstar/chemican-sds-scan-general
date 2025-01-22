<template>
  <span>
    <v-btn
      v-if="
        statusId === StatusId.SECOND_CHECK_DONE.value ||
        statusId === StatusId.ERROR_RECONFIRMATION.value
      "
      elevation="0"
      color="primary"
      class="ml-3"
      outlined
      :disabled="disabled"
      @click="toggleIsOpenDialog"
    >
      {{ $t(sharedMessages.reanalysisRequest) }}
    </v-btn>
    <v-dialog v-model="isOpenDialog" width="500">
      <v-card>
        <v-card-title>
          <span class="text-h5 mb-2">{{
            $t(sharedMessages.reanalysisRequest)
          }}</span>
        </v-card-title>
        <v-card-text>
          <p class="mb-3">{{ $t(sharedMessages.reanalysisPrompt) }}</p>

          <v-textarea
            v-model="reanalysisSdsComment"
            outlined
            name="input"
            hide-details="auto"
          ></v-textarea>
        </v-card-text>
        <v-card-actions>
          <v-btn color="gray" text @click="closeIsOpenDialog">
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="reanalysisSdsComment === ''"
            color="primary"
            text
            @click="handlSubmitReanalysisSds"
          >
            {{ $t(sharedMessages.reanalysisRequest) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </span>
</template>

<script lang="ts" setup>
import { StatusId } from '@/lib/enum';
import store from '@/store';
import { dispatchCreateReanalysisSds } from '@/store/main/actionsMain';
import { ref } from 'vue';
import sharedMessages from '@/lib/shared-messages';

const props = defineProps<{
  statusId: number;
  sdsUuid: string;
  disabled: boolean;
}>();

const isOpenDialog = ref<boolean>(false);
const reanalysisSdsComment = ref<string>('');

const toggleIsOpenDialog = () => {
  isOpenDialog.value = !isOpenDialog.value;
};

const closeIsOpenDialog = () => {
  isOpenDialog.value = false;
  reanalysisSdsComment.value = '';
};

const handlSubmitReanalysisSds = async (): Promise<void> => {
  await dispatchCreateReanalysisSds(store, {
    sdsId: props.sdsUuid,
    comment: reanalysisSdsComment.value,
  });
  closeIsOpenDialog();
};
</script>
