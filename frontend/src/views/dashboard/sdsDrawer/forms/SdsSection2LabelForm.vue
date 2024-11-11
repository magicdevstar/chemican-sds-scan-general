<template>
  <v-form
    ref="form"
    class="sds-table-section2"
    :value="isValid"
    @input="updateIsValid"
  >
    <v-container class="pl-5 pr-5 pb-5" :class="isEditing ? 'editable' : ''">
      <v-row no-gutters>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/bomb.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(bomb)}`"
            :height="height"
            :width="width"
            @click="updateBomb(!bomb)"
          />
          <p class="content-item-title">{{ $t(m.bombExplosion) }}</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/fire.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(fire)}`"
            :height="height"
            :width="width"
            @click="updateFire(!fire)"
          />
          <p class="content-item-title">{{ $t(m.fire) }}</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/fire_circle.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(fireCircle)}`"
            :height="height"
            :width="width"
            @click="updateFireCircle(!fireCircle)"
          />
          <p class="content-item-title">{{ $t(m.fireCircle) }}</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/gas.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(gas)}`"
            :height="height"
            :width="width"
            @click="updateGas(!gas)"
          />
          <p class="content-item-title">{{ $t(m.gasCylinder) }}</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/corrosion.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(corrosion)}`"
            :height="height"
            :width="width"
            @click="updateCorrosion(!corrosion)"
          />
          <p class="content-item-title">{{ $t(m.corrosive) }}</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/toxic.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(toxic)}`"
            :height="height"
            :width="width"
            @click="updateToxic(!toxic)"
          />
          <p class="content-item-title">{{ $t(m.skull) }}</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/exclamation.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(exclamation)}`"
            :height="height"
            :width="width"
            @click="updateExclamation(!exclamation)"
          />
          <p class="content-item-title">{{ $t(m.exclamation) }}</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/health.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(health)}`"
            :height="height"
            :width="width"
            @click="updateHealth(!health)"
          />
          <p class="content-item-title">{{ $t(m.healthHazard) }}</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/environment.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(environment)}`"
            :height="height"
            :width="width"
            @click="updateEnvironment(!environment)"
          />
          <p class="content-item-title">{{ $t(m.environment) }}</p>
        </v-col>
      </v-row>
    </v-container>
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { VForm } from 'vuetify/lib/components';
import { defineMessages } from '@/lib/i18n';

const m = defineMessages({
  bombExplosion: '爆弾の爆発',
  fire: '炎',
  fireCircle: '円上の炎',
  gasCylinder: 'ガスボンベ',
  corrosive: '腐食性',
  skull: 'どくろ',
  exclamation: '感嘆符',
  healthHazard: '健康有害性',
  environment: '環境',
});

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  bomb: {
    type: Boolean,
    required: true,
  },
  fire: {
    type: Boolean,
    required: true,
  },
  fireCircle: {
    type: Boolean,
    required: true,
  },
  gas: {
    type: Boolean,
    required: true,
  },
  toxic: {
    type: Boolean,
    required: true,
  },
  corrosion: {
    type: Boolean,
    required: true,
  },
  exclamation: {
    type: Boolean,
    required: true,
  },
  health: {
    type: Boolean,
    required: true,
  },
  environment: {
    type: Boolean,
    required: true,
  },
});

const form = ref<InstanceType<typeof VForm> | null>(null);
const isValid = ref<boolean>(false);

const aspectRatio: number = 1 / 1;
const height = 100;
const width = 100;
const opacity = (value: boolean): number => {
  return value ? 1 : 0.1;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:bomb', data: boolean): void;
  (e: 'update:fire', data: boolean): void;
  (e: 'update:fireCircle', data: boolean): void;
  (e: 'update:gas', data: boolean): void;
  (e: 'update:toxic', data: boolean): void;
  (e: 'update:corrosion', data: boolean): void;
  (e: 'update:exclamation', data: boolean): void;
  (e: 'update:health', data: boolean): void;
  (e: 'update:environment', data: boolean): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateBomb = (e: boolean) => {
  if (props.isEditing) {
    emits('update:bomb', e);
  }
};

const updateFire = (e: boolean) => {
  if (props.isEditing) {
    emits('update:fire', e);
  }
};

const updateFireCircle = (e: boolean) => {
  if (props.isEditing) {
    emits('update:fireCircle', e);
  }
};

const updateGas = (e: boolean) => {
  if (props.isEditing) {
    emits('update:gas', e);
  }
};

const updateToxic = (e: boolean) => {
  if (props.isEditing) {
    emits('update:toxic', e);
  }
};

const updateCorrosion = (e: boolean) => {
  if (props.isEditing) {
    emits('update:corrosion', e);
  }
};

const updateExclamation = (e: boolean) => {
  if (props.isEditing) {
    emits('update:exclamation', e);
  }
};

const updateHealth = (e: boolean) => {
  if (props.isEditing) {
    emits('update:health', e);
  }
};

const updateEnvironment = (e: boolean) => {
  if (props.isEditing) {
    emits('update:environment', e);
  }
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
