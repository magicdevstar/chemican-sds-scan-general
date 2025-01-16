<template>
  <v-dialog
    v-model="localValue"
    width="500"
    :retain-focus="false"
    @click:outside="closeDialog"
    @keydown.esc="closeDialog"
  >
    <v-card>
      <v-card-title class="text-h5 lighten-2"
        >{{
          formData.id
            ? $t(sharedMessages.updateTag)
            : $t(sharedMessages.addTagName)
        }}
      </v-card-title>
      <v-card-text>
        <div>
          <div v-if="formData.name" class="tag-display">
            <v-chip
              :style="{
                backgroundColor: `rgba(${getColor(formData.color)}, 0.24)`,
                color: `rgba(${getColor(formData.color)}, 1)`,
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
              :label="$t(sharedMessages.tagName)"
              type="text"
              outlined
              dense
            />
            <div>
              <span>{{ $t(sharedMessages.color) }}</span>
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
        <v-btn color="cancel" text @click="closeDialog">
          {{ $t(sharedMessages.cancel) }}
        </v-btn>
        <v-btn
          color="primary"
          text
          :disabled="!isValidForm"
          @click="handleSubmit"
        >
          {{
            formData.id ? $t(sharedMessages.update) : $t(sharedMessages.create)
          }}
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue';
import { colors, getColor } from '@/views/pages/companyTags/colors';
import { isValidLength, required } from '@/lib/rule';
import sharedMessages from '@/lib/shared-messages';
import { VForm } from 'vuetify/lib/components';
import { CompanyTagFormData, useTagComposable } from '@/composables/useTag';

const props = defineProps<{
  value: boolean; // Dialog open/close
  selectedTag?: CompanyTagFormData;
}>();

const emit = defineEmits<{
  (e: 'input', value: boolean): void;
  (e: 'submitted'): void;
}>();

const { createCompanyTag, updateCompanyTag } = useTagComposable();
const isValidForm = ref<boolean>(false);
const form = ref<InstanceType<typeof VForm> | null>(null);
const formData = ref<CompanyTagFormData>({ name: '', color: 0 });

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

watch(
  () => props.selectedTag,
  (newValue) => {
    if (newValue) {
      formData.value = {
        name: newValue.name,
        color: newValue.color,
        id: newValue.id,
      };
    }
  }
);

const handleSubmit = async () => {
  if (formData.value.id) {
    await updateCompanyTag(
      formData.value.id,
      formData.value.name,
      formData.value.color
    );
  } else {
    await createCompanyTag(formData.value);
  }
  emit('submitted');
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
