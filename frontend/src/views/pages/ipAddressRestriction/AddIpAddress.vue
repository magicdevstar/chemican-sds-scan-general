<template>
  <div>
    <v-btn color="primary" @click="showDialog = true">
      <v-icon left>mdi-plus</v-icon>
      {{ $t(sharedMessages.addWhitelistIpAddress) }}
    </v-btn>
    <v-dialog
      v-model="showDialog"
      width="500"
      :retain-focus="false"
      @click:outside="showDialog = false"
      @keydown:esc="showDialog = false"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.addWhitelistIpAddress) }}
        </v-card-title>
        <v-card-text>
          <v-form v-model="isValidForm" @input="updateIsValidForm">
            <p class="mb-0 text-right primary--text">
              {{ $t(m.currentIpAddress) }}: {{ clientIp }}
            </p>
            <v-text-field
              :value="formData.ipAddress"
              :rules="[required, isIpAddress]"
              name="ipAddrss"
              :label="$t(m.ipAddress)"
              type="text"
              outlined
              dense
              @input="updateIpAddress"
            />

            <v-text-field
              :value="formData.name"
              name="name"
              :rules="[isValidLength(45)]"
              :label="$t(sharedMessages.nameForManagement)"
              type="text"
              outlined
              dense
              @input="updateName"
            />
          </v-form>
        </v-card-text>
        <v-divider></v-divider>
        <v-card-actions>
          <v-btn color="cancel" text @click="showDialog = false">
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="!isValidForm"
            color="primary"
            text
            @click="postAddWhitelistIpAddress"
          >
            {{ $t(sharedMessages.create) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { isIpAddress, required, isValidLength } from '@/lib/rule';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';
import { store } from '@/store/index';
import {
  dispatchCreateCompanyWhitelistIp,
  dispatchGetClientIp,
} from '@/store/main/actionsMain';
import { AxiosError } from 'axios';
import { commitAddNotification } from '@/store/main/mutations';
import { readAssertedCompanyId } from '@/store/main/getters';

type FormData = {
  ipAddress: string;
  name: string;
  clientIp: string;
};

const emits = defineEmits<{
  (e: 'refresh:ipAddressList'): void;
}>();

const showDialog = ref<boolean>(false);
const formData = ref<Partial<FormData>>({});
const isValidForm = ref<boolean>(false);
const clientIp = ref<string>('');

const m = defineMessages({
  currentIpAddress: '現在のIPアドレス',
  ipAddress: 'IPアドレス',
});

const updateIsValidForm = (isValid: boolean) => {
  console.log(`valid = ${isValid}`);
  isValidForm.value = isValid;
};

const updateIpAddress = (value: string) => {
  formData.value = {
    ...formData.value,
    ipAddress: value,
  };
};
const updateName = (value: string) => {
  formData.value = {
    ...formData.value,
    name: value,
  };
};

const postAddWhitelistIpAddress = async (): Promise<void> => {
  // the data already validated by v-form
  const data = formData.value as FormData;

  try {
    await dispatchCreateCompanyWhitelistIp(store, {
      payload: {
        ip_address: data.ipAddress,
        name: data.name,
      },
      companyId: readAssertedCompanyId(store),
    });
  } catch (error) {
    console.error(error);
    if (error instanceof AxiosError) {
      commitAddNotification(store, {
        messageKey: sharedMessages.responseError,
        messageValues: {
          detail: error.response?.data ?? error.message,
        },
        color: 'error',
      });
    } else {
      commitAddNotification(store, {
        messageKey: sharedMessages.genericError,
        color: 'error',
      });
    }
  } finally {
    showDialog.value = false;
    emits('refresh:ipAddressList');
  }
};

const getClientIp = async (): Promise<void> => {
  const response = await dispatchGetClientIp(store);

  if (!response) {
    return;
  }

  clientIp.value = response.data['ip_address'];
};

onMounted(async () => {
  await getClientIp();
});
</script>
