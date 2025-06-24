<template>
  <v-dialog v-model="visible" width="680" persistent>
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

      <v-card-text class="py-5">
        {{ $t(m.authSetupComplete) }}
      </v-card-text>

      <v-divider></v-divider>

      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn
          color="primary"
          class="font-weight-bold"
          text
          @click="handleConfirmAction"
        >
          {{ $t(m.logoutButton) }}
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { computed } from 'vue';
import { defineMessages } from '@/lib/i18n';

const m = defineMessages({
  authSetupComplete:
    '2要素認証の設定が完了しました。現在ログアウトしています。ログアウトされますので、再度ログインする際に、設定した二要素認証を使用してログインを完了してください。',
  logoutButton: 'ログアウトする',
});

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

const handleConfirmAction = () => {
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
