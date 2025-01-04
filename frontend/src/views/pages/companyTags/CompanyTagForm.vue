<template>
  <div>
    <div v-if="formData.name" class="tag-display">
      <v-chip
        :style="{
          backgroundColor: `rgba(${chipColor(formData.color)}, 0.24)`,
          color: `rgba(${chipColor(formData.color)}, 1)`,
        }"
      >
        {{ formData.name }}
      </v-chip>
    </div>

    <v-form ref="form" v-model="isValidForm" @input="tagAddForm">
      <v-text-field
        :value="formData.name"
        :rules="[required, isValidLength(45)]"
        name="name"
        label="タグ名"
        type="text"
        outlined
        dense
        @input="updateName"
      />
      <div>
        <span>カラー</span>
        <v-row>
          <v-col
            v-for="(color, index) in colors"
            :key="color"
            class="d-flex justify-center"
          >
            <v-btn
              :style="{ backgroundColor: color }"
              class="color-btn"
              @click="updateColor(index + 1)"
            ></v-btn>
          </v-col>
        </v-row>
      </div>
    </v-form>
  </div>
</template>

<script setup lang="ts">
import { ref, watch, onMounted } from 'vue';
import { isValidLength, required } from '@/lib/rule';
import { VForm } from 'vuetify/lib/components';
import { CompanyTagFormData } from '@/composables/useTag';

const props = defineProps<{ formData: CompanyTagFormData }>();

const colors = [
  '#F44336',
  '#E91E63',
  '#9C27B0',
  '#673AB7',
  '#3F51B5',
  '#1976D2',
  '#0288D1',
  '#00838F',
  '#00796B',
  '#2E7D32',
  '#689F38',
  '#AFB42B',
  '#FDD835',
  '#FFB300',
  '#F57C00',
  '#FF5722',
  '#795548',
  '#607D8B',
];

const isValidForm = ref<boolean>(false);
const form = ref<InstanceType<typeof VForm> | null>(null);

const emits = defineEmits<{
  (e: 'update:addTagForm', data: boolean): void;
  (e: 'update:formData', data: { name: string; color: number }): void;
  (e: 'update:isValidForm', data: boolean): void;
}>();

const tagAddForm = (e: boolean) => {
  emits('update:addTagForm', e);
};

const updateName = (e: string) => {
  const updatedFormData = { ...props.formData, name: e };
  emits('update:formData', updatedFormData);
};

const updateColor = (e: number) => {
  const updatedFormData = { ...props.formData, color: e };
  emits('update:formData', updatedFormData);
};

watch(
  props.formData,
  () => {
    // Sync the updated formData from parent if necessary
  },
  { deep: true }
);

watch(
  isValidForm,
  () => {
    emits('update:isValidForm', isValidForm.value);
  }
);

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});

const chipColor = (colorCode: number): string => {
  switch (colorCode) {
    case 1:
      return '244,67,54';
    case 2:
      return '233,30,99';
    case 3:
      return '156,39,176';
    case 4:
      return '103,58,183';
    case 5:
      return '63,81,181';
    case 6:
      return '25,118,210';
    case 7:
      return '2,136,209';
    case 8:
      return '0,131,143';
    case 9:
      return '0,121,107';
    case 10:
      return '46,125,50';
    case 11:
      return '104,159,56';
    case 12:
      return '175,180,43';
    case 13:
      return '253,216,53';
    case 14:
      return '255,179,0';
    case 15:
      return '245,124,0';
    case 16:
      return '255,87,34';
    case 17:
      return '121,85,72';
    case 18:
      return '96,125,139';
    default:
      return '0,150,136';
  }
};
</script>

<style scoped>
.color-btn {
  width: 20px !important;
  height: 20px !important;
  min-width: 20px !important;
  border-radius: 4px !important; /* Remove border radius to make them square */
  margin: 0px !important;
  padding: 0px !important;
  box-shadow: 0px 2px 2px rgba(0, 0, 0, 0.2) !important; /* Add shadow for better appearance */
}

.tag-display {
  display: flex;
  margin: 16px;
}
</style>
