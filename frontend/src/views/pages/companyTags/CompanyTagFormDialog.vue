<template>
  <v-dialog
    v-model="localValue"
    width="500"
    :retain-focus="false"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <v-card>
      <v-card-title class="text-h5 lighten-2"> タグ名の追加 </v-card-title>
      <v-card-text>
        {{ formData }}
        <div>
          <div v-if="formData.name" class="tag-display">
            <v-chip
              :style="{
                backgroundColor: `rgba(${getChipColor(formData.color)}, 0.24)`,
                color: `rgba(${getChipColor(formData.color)}, 1)`,
              }"
            >
              {{ formData.name }}
            </v-chip>
          </div>

          <v-form ref="form" v-model="isValidForm">
            <v-text-field
              v-model="formData.name"
              :rules="[required, isValidLength(45)]"
              name="name"
              label="タグ名"
              type="text"
              outlined
              dense
            />
            <div>
              <span>カラー</span>
              <v-row>
                <v-col
                  v-for="(color, index) in colors"
                  :key="color.hex"
                  class="d-flex justify-center"
                >
                  <v-btn
                    :style="{ backgroundColor: color.hex }"
                    class="color-btn"
                    @click="formData.color = index + 1"
                  ></v-btn>
                </v-col>
              </v-row>
            </div>
          </v-form>
        </div>
      </v-card-text>

      <v-divider></v-divider>

      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn color="cancel" text @click="closeDialog"> キャンセル </v-btn>
        <v-btn
          color="primary"
          text
          :disabled="!isValidForm"
          @click="handleSubmit"
        >
          作成する
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue';
import { isValidLength, required } from '@/lib/rule';
import { VForm } from 'vuetify/lib/components';
import { CompanyTagFormData, useTagComposable } from '@/composables/useTag';

const props = defineProps<{
  value: boolean; // Dialog open/close
  initFormData?: CompanyTagFormData;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'created'): void;
}>();

const { createCompanyTag } = useTagComposable();
const isValidForm = ref<boolean>(false);
const form = ref<InstanceType<typeof VForm> | null>(null);
const formData = ref<CompanyTagFormData>(
  props.initFormData ? { ...props.initFormData } : { name: '', color: 0 }
);

// for Dialog control
const localValue = ref(props.value);
watch(
  () => props.value,
  (newValue) => {
    localValue.value = newValue;
  }
);
const closeDialog = () => {
  formData.value = { name: '', color: 0 };
  emit('input', false);
};

// NOTE: DO NOT change the order of the colors
// because color saved in DB is based on the index of the colors array
const colors = [
  { hex: '#F44336', rgb: '244,67,54' },
  { hex: '#E91E63', rgb: '233,30,99' },
  { hex: '#9C27B0', rgb: '156,39,176' },
  { hex: '#673AB7', rgb: '103,58,183' },
  { hex: '#3F51B5', rgb: '63,81,181' },
  { hex: '#1976D2', rgb: '25,118,210' },
  { hex: '#0288D1', rgb: '2,136,209' },
  { hex: '#00838F', rgb: '0,131,143' },
  { hex: '#00796B', rgb: '0,121,107' },
  { hex: '#2E7D32', rgb: '46,125,50' },
  { hex: '#689F38', rgb: '104,159,56' },
  { hex: '#AFB42B', rgb: '175,180,43' },
  { hex: '#FDD835', rgb: '253,216,53' },
  { hex: '#FFB300', rgb: '255,179,0' },
  { hex: '#F57C00', rgb: '245,124,0' },
  { hex: '#FF5722', rgb: '255,87,34' },
  { hex: '#795548', rgb: '121,85,72' },
  { hex: '#607D8B', rgb: '96,125,139' },
];

const getChipColor = (colorIndex: number) => {
  if (colorIndex === 0) {
    const defaultColor = { hex: '#009688', rgb: '0,150,136' };
    return defaultColor.rgb;
  }
  return colors[colorIndex - 1].rgb;
};

const handleSubmit = async () => {
  await createCompanyTag(formData.value);
  emit('created');
  closeDialog();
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
