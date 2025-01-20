<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left">{{ $t(sharedMessages.whitelistIpAddress) }}</th>
          <th class="text-left">{{ $t(sharedMessages.nameForManagement) }}</th>
          <th class="text-left">{{ $t(sharedMessages.creationDate) }}</th>
          <th class="text-left">{{ $t(m.actions) }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="whitelistIp in whitelistIps" :key="whitelistIp.ipAddress">
          <td>{{ whitelistIp.ipAddress }}</td>
          <td>{{ whitelistIp.name }}</td>
          <td>{{ formatToDate(whitelistIp.created_at) }}</td>
          <td>
            <v-tooltip bottom>
              <template #activator="tooltipActivator">
                <v-btn
                  :disabled="!hasPermission(P.ALLOWED_IP_ADDRESS_DELETE)"
                  class="ma-2"
                  icon
                  x-small
                  color="error"
                  v-bind="{
                    ...tooltipActivator.attrs,
                  }"
                  v-on="{ ...tooltipActivator.on }"
                  @click.stop="
                    dialog = true;
                    deleteTarget = whitelistIp.ipAddress;
                  "
                >
                  <v-icon>mdi-delete</v-icon>
                </v-btn>
              </template>
              <span>{{ $t(sharedMessages.deleteThisIpAddress) }}</span>
            </v-tooltip>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
    <v-dialog v-model="dialog" width="500" :retain-focus="false">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(m.confirmDeleteIpAddress) }}
        </v-card-title>
        <v-card-text>{{
          $t(sharedMessages.operationIrreversible)
        }}</v-card-text>
        <v-card-text>{{
          $t(m.ipAddressToDelete, { deleteTarget })
        }}</v-card-text>

        <v-divider></v-divider>

        <v-card-actions>
          <v-btn color="error" text @click="deleteCompanyWhitelistIp()">
            {{ $t(sharedMessages.delete) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="primary" text @click="dialog = false">
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { formatToDate } from '@/utils/datetime';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  confirmDeleteIpAddress: 'IPアドレスを削除しますか？',
  ipAddressToDelete: '削除するIPアドレスは {deleteTarget} です',
  actions: 'アクション',
});

interface WhitelistIp {
  ipAddress: string;
  name: string;
  created_at: string;
}

defineProps<{
  whitelistIps: WhitelistIp[];
}>();

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const emits = defineEmits<{
  (e: 'deleteCompanyWhitelistIp', ipAddress: string): void;
}>();

const dialog = ref<boolean>(false);
const deleteTarget = ref<string | boolean>(false);

const deleteCompanyWhitelistIp = (): void => {
  emits('deleteCompanyWhitelistIp', deleteTarget.value);
  dialog.value = false;
};
</script>
