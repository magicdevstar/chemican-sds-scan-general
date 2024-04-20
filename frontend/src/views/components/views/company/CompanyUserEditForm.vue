<template>
  <v-form ref="form" v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">氏名</p>
    <p>{{ `${user.last_name}${user.middle_name}${user.first_name}` }}</p>

    <div>
      <v-autocomplete
        :items="selectableDepartments"
        v-model="user.departments"
        label="部署"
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
        v-model="user.role_id"
        :items="roleList"
        :rules="[required]"
        name="roleId"
        label="権限"
        outlined
        dense
      />
    </div>
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { User } from '@/interfaces/vuex/user';
import { roleList } from '@/lib/formItem';
import { required } from '@/lib/rule';
import { Department } from '@/interfaces/model/general/department';

defineProps<{
  user: User;
  selectableDepartments: Department[];
  isValidForm: boolean;
}>();
const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
}>();

const isValidForm = ref<boolean>(false);
const form = ref<any | null>(null);

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};
</script>

<style scoped lang="scss">
</style>
