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
        {{ $t(titleKey) }}
      </v-card-title>

      <v-card-text class="py-5">
        <i18n :path="messageKey" tag="span">
          <template #loginInfo>
            <strong>{{ $t(m.reloginRequired) }}</strong>
          </template>
        </i18n>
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
          {{ $t(sharedMessages.cancel) }}
        </v-btn>
        <v-btn
          v-if="forActivation"
          color="primary"
          class="font-weight-bold"
          text
          @click="handleOpenAction"
        >
          {{ $t(m.enable) }}
        </v-btn>
        <v-btn
          v-else
          color="error"
          class="font-weight-bold"
          text
          @click="handleOpenAction"
        >
          {{ $t(m.disable) }}
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { computed, ref, watch } from 'vue';
import { defineMessages } from '@/lib/i18n';
import { i18n as i18nModule } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';

const $t = i18nModule.t.bind(i18nModule);

const m = defineMessages({
  enable: '有効にする',
  disable: '無効にする',
  reloginRequired: 'ログアウトされ、再度ログインする必要があります',
  dialogActivationMessage: '二要素認証を設定完了した後に、{loginInfo}',
  dialogDeactivateTfa:
    '二要素認証を無効にすると、アカウントのセキュリティが低下します。本当に無効にしますか？',
  dialogDeactivateSmsAuth:
    'SMS認証を無効にすると、アカウントのセキュリティが低下します。本当に無効にしますか？',
  dialogDeactivateTotpAuth:
    'Authenticator App認証を無効にすると、アカウントのセキュリティが低下します。本当に無効にしますか？',
  disableSmsAuth: 'SMS認証を無効にする',
  disableTotpAuth: 'Authenticator App認証を無効にする',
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
  mode: {
    type: String,
    required: true,
  },
});

const titleKey = ref('');
const messageKey = ref('');

watch(
  () => props.isOpen,
  (isOpen) => {
    if (!isOpen) return;

    if (props.mode === 'phone_code') {
      titleKey.value = props.forActivation
        ? sharedMessages.enableSmsAuth
        : m.disableSmsAuth;

      if (props.forActivation) {
        messageKey.value = m.dialogActivationMessage;
      } else {
        messageKey.value = props.forActivation
          ? m.dialogDeactivateTfa
          : m.dialogDeactivateSmsAuth;
      }
    } else if (props.mode === 'totp') {
      titleKey.value = props.forActivation
        ? sharedMessages.enableTotpAuth
        : m.disableTotpAuth;

      if (props.forActivation) {
        messageKey.value = m.dialogActivationMessage;
      } else {
        messageKey.value = props.forActivation
          ? m.dialogDeactivateTfa
          : m.dialogDeactivateTotpAuth;
      }
    }
  },
  { immediate: true }
);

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
