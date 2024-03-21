<template>
  <v-form ref="form" v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">氏名</p>
    <p>{{ `${user.last_name}${user.middle_name}${user.first_name}` }}</p>

    <div class="role-select">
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

defineProps<{
  user: User;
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
.role-select {
  width: 200px;
}
</style>
