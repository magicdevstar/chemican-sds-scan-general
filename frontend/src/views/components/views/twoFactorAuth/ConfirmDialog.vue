<template>
  <v-dialog
    v-model="visible"
    width="680"
    @click:outside="handleCloseAction"
    @keydown.esc="handleCloseAction"
  >
    <v-card style="color: #000 !important">
      <v-progress-linear
        slot="progress"
        color="primary"
        height="10"
        indeterminate
      ></v-progress-linear>

      <v-card-title class="text-h5 lighten-2 title">
        {{ titleText }}
      </v-card-title>

      <v-card-text v-if="forActivation" class="py-5">
        二要素認証を設定完了した後に、<strong
          >ログアウトされ、再度ログインする必要があります</strong
        >
      </v-card-text>
      <v-card-text v-else class="py-5">
        二要素認証を無効にすると、アカウントのセキュリティが低下します。本当に無効にしますか？
      </v-card-text>

      <v-divider></v-divider>

      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn
          class="font-weight-bold"
          color="cancel"
          text
          @click="handleCloseAction"
        >
          キャンセル
        </v-btn>
        <v-btn
          v-if="forActivation"
          color="primary"
          class="font-weight-bold"
          text
          @click="handleOpenAction"
        >
          有効にする
        </v-btn>
        <v-btn
          v-else
          color="error"
          class="font-weight-bold"
          text
          @click="handleOpenAction"
        >
          無効にする
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { computed } from 'vue';

const props = defineProps({
  forActivation: {
    type: Boolean,
    required: true,
  },
  isOpen: {
    type: Boolean,
    required: true,
  },
  titleText: {
    type: String,
    required: true,
  },
});

const emits = defineEmits(['closeDialog', 'openDialog']);

const handleCloseAction = () => {
  emits('closeDialog');
};

const handleOpenAction = () => {
  emits('openDialog');
};

const visible = computed(() => props.isOpen);
</script>

<style lang="scss" scoped>
.title {
  background-color: #e9e9e9;
  color: #3d7a64;
  font-weight: 700 !important;
}

.theme--light.v-card > .v-card__subtitle,
.theme--light.v-card > .v-card__text {
  color: #000000;
}
</style>
