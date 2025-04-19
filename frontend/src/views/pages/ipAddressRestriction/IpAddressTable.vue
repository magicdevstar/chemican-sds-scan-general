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
        <tr v-for="whitelistIp in ipAddressList" :key="whitelistIp.ip_address">
          <td>{{ whitelistIp.ip_address }}</td>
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
                    deleteTargetIpAddress = whitelistIp.ip_address;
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
    <DeleteIpAddress
      :target-ip-address="deleteTargetIpAddress"
      @reset:targetIpAddress="handleResetDeleteTargetIpAddress"/>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { usePermissionComposable } from '@/composables/usePermission';
import { formatToDate } from '@/utils/datetime';
import sharedMessages from '@/lib/shared-messages';
import DeleteIpAddress from '@/views/pages/ipAddressRestriction/DeleteIpAddress.vue';
import { defineMessages } from '@/lib/i18n';
import { CompanyWhiteListIpGetResponse } from '@/interfaces/api/general/company';

defineProps<{
  ipAddressList: CompanyWhiteListIpGetResponse['data'];
}>();

const emits = defineEmits<{
 (e: 'refresh:ipAddressList'): void;
}>();

const m = defineMessages({
    actions: 'アクション',
  });

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();
const deleteTargetIpAddress = ref<string>();

const handleResetDeleteTargetIpAddress = (withRefresh?: boolean) => {
  deleteTargetIpAddress.value = undefined;

  if (withRefresh) {
    emits('refresh:ipAddressList');
  }
};
</script>
