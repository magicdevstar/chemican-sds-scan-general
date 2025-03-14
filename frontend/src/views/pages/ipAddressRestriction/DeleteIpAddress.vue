<template>
  <v-dialog
    :value="!!targetIpAddress"
    width="500"
    :retain-focus="false"
    @click:outside="emits('reset:targetIpAddress')"
    @keydown:esc="emits('reset:targetIpAddress')"
  >
    <v-card>
      <v-card-title class="text-h5 lighten-2">
        {{ $t(m.confirmDeleteIpAddress) }}
      </v-card-title>
      <v-card-text>{{ $t(sharedMessages.operationIrreversible) }}</v-card-text>
      <v-card-text>{{
        $t(m.ipAddressToDelete, { targetIpAddress })
      }}</v-card-text>

      <v-divider></v-divider>

      <v-card-actions>
        <v-btn color="error" text @click="deleteCompanyWhitelistIp">
          {{ $t(sharedMessages.delete) }}
        </v-btn>
        <v-spacer></v-spacer>
        <v-btn color="primary" text @click="emits('reset:targetIpAddress')">
          {{ $t(sharedMessages.cancel) }}
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import sharedMessages from '@/lib/shared-messages';
import { defineMessages } from '@/lib/i18n';
import { dispatchDeleteCompanyWhitelistIp } from '@/store/main/actionsMain';
import { readAssertedCompanyId } from '@/store/main/getters';
import store from '@/store';

const props = defineProps<{
  targetIpAddress?: string;
}>();

const emits = defineEmits<{
  (e: 'reset:targetIpAddress', withRefresh?: boolean): void;
}>();

const m = defineMessages({
  confirmDeleteIpAddress: 'IPアドレスを削除しますか？',
  ipAddressToDelete: '削除するIPアドレスは {targetIpAddress} です',
});

const deleteCompanyWhitelistIp = async () => {
  const ipAddress = props.targetIpAddress as string;

  try {
    await dispatchDeleteCompanyWhitelistIp(store, {
      companyId: readAssertedCompanyId(store),
      ipAddress,
    });
  } finally {
    emits('reset:targetIpAddress', true);
  }
};
</script>
