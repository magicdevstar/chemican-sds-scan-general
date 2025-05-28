<template>
  <v-form
    ref="form"
    class="sds-table-section1 flex-table-container"
    :value="isValid"
    @input="updateIsValid"
  >
    <v-container class="px-5 mt-5">
      <v-row>
        <v-col cols="12">
          <v-text-field
            :value="name"
            :readonly="!isEditing"
            :rules="[required]"
            :label="$t(sharedMessages.companyIdentification)"
            outlined
            class="sds-input"
            @input="updateName"
          ></v-text-field>
          <v-text-field
            :readonly="!isEditing"
            :value="address"
            :label="$t(sharedMessages.addressLong)"
            outlined
            class="sds-input"
            @input="updateAddress"
          ></v-text-field>
          <!-- Hide department column for now because of bussiness side matters -->
          <v-text-field
            v-if="false"
            :readonly="!isEditing"
            :value="department"
            :label="$t(sharedMessages.section1Department)"
            outlined
            class="sds-input"
            @input="updateDepartment"
          ></v-text-field>
          <v-text-field
            :readonly="!isEditing"
            :value="email"
            :label="$t(sharedMessages.emailLabel)"
            outlined
            class="sds-input"
            @input="updateEmail"
          ></v-text-field>
          <v-combobox
            :value="parsePhone(phone)"
            :readonly="!isEditing"
            :items="textFormList"
            :rules="[requiredSelection, isNumberAndHyphenArray]"
            style="min-height: 0px"
            name="phone"
            :label="$t(sharedMessages.phoneLabel)"
            :hint="$t(sharedMessages.phoneLabel)"
            chips
            outlined
            multiple
            deletable-chips
            class="sds-input"
            @change="updatePhone"
          />
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, onUpdated, ref } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import { textFormList } from '@/lib/formItem';
import {
  isNumberAndHyphenArray,
  required,
  requiredSelection,
} from '@/lib/rule';
import { VForm } from 'vuetify/lib/components';
import sharedMessages from '@/lib/shared-messages';

defineProps<{
  isEditing: boolean;
  isValid: boolean;
  name: string;
  address: string;
  department: string;
  phone: string;
  email: string;
}>();

const form = ref<InstanceType<typeof VForm> | null>(null);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:name', data: string): void;
  (e: 'update:address', data: string): void;
  (e: 'update:department', data: string): void;
  (e: 'update:phone', data: string): void;
  (e: 'update:email', data: string): void;
}>();

const parsePhone = (phoneNumber: string): Array<string> => {
  return phoneNumber.split('|');
};

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const updateName = (e: string): void => {
  emits('update:name', e);
};

const updateAddress = (e: string): void => {
  emits('update:address', e);
};

const updateDepartment = (e: string) => {
  emits('update:department', e);
};

const updatePhone = (e: Array<string | FormItem>): void => {
  const phoneList: Array<string> = [];
  for (const item of e) {
    if (typeof item == 'string') {
      phoneList.push(item);
    } else if (item?.text) {
      phoneList.push(item.text);
    } else {
      phoneList.push('');
    }
  }
  emits('update:phone', phoneList.join('|'));
};

const updateEmail = (e: string): void => {
  emits('update:email', e);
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
