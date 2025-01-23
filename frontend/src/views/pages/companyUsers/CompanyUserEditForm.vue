<template>
  <v-form ref="form" v-model="localIsValidForm" @input="updateIsValidForm">
    <p class="mb-0">{{ $t(sharedMessages.name) }}</p>
    <p>
      {{
        `${localUser.last_name}${localUser.middle_name}${localUser.first_name}`
      }}
    </p>

    <div>
      <v-autocomplete
        v-model="localUser.departments"
        :items="selectableDepartments"
        :label="$t(sharedMessages.departments)"
        dense
        outlined
        item-text="name"
        item-value="uuid"
        multiple
        return-object
      ></v-autocomplete>
    </div>

    <div>
      <v-select
        v-model="localUser.role_id"
        :items="roleList"
        :rules="[required]"
        name="roleId"
        :label="$t(sharedMessages.role)"
        outlined
        dense
      />
    </div>
  </v-form>
</template>

<script setup lang="ts">
import { ref, toRefs } from 'vue';
import { User } from '@/interfaces/vuex/user';
import { roleList } from '@/lib/formItem';
import { required } from '@/lib/rule';
import { Department } from '@/interfaces/model/general/department';
import { VForm } from 'vuetify/lib/components';
import sharedMessages from '@/lib/shared-messages';

const props = defineProps<{
  user: User;
  selectableDepartments: Department[];
  isValidForm: boolean;
}>();

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
}>();

const { user, isValidForm } = toRefs(props);

const localUser = ref({ ...user.value });
const localIsValidForm = ref<boolean>(isValidForm.value);

const form = ref<InstanceType<typeof VForm> | null>(null);

const updateIsValidForm = (e: boolean) => {
  localIsValidForm.value = e;
  emits('update:isValidForm', e);
};
</script>

<style scoped lang="scss"></style>
