<template>
  <div>
    <span class="subtitle-2">{{ $t(filterPanelStatusLabel) }}</span>
    <div class="select-wrap">
      <span class="select-label">{{ $t(sharedMessages.selectPlease) }}</span>
      <v-select
        :value="props.selectValue"
        :items="props.selectList"
        multiple
        class="status-select"
        @input="emits('handleInput', $event)"
      >
        <template #item="{ item, attrs, on }">
          <v-list-item v-slot="{ active }" v-bind="attrs" v-on="on">
            <v-list-item-action>
              <v-checkbox :input-value="active" />
            </v-list-item-action>
            <v-list-item-content>
              <v-list-item-title>
                <StateChip :value="item.value" :class="item.state" />
              </v-list-item-title>
            </v-list-item-content>
          </v-list-item>
        </template>
      </v-select>
    </div>
    <StateChip
      v-for="state in currentFilteredStatus"
      :key="state.value"
      :value="state.value"
      :class="`${state.state} mb-2 mr-2`"
      @closeEvent="emits('handleRemove', state.value)"
    />
  </div>
</template>

<script lang="ts" setup>
import StateChip from '@/components/StateChip.vue';
import { SdsesFilterParams, UseSdsFilter } from '@/composables/useSdsFilter';
import { UnwrapRef } from 'vue';
import sharedMessages from '@/lib/shared-messages';

type StateList = UnwrapRef<UseSdsFilter['statusOptions']>;
type StatusFilterValue = SdsesFilterParams['statusGroupId'];

const props = defineProps<{
  selectList: StateList;
  selectValue: StatusFilterValue;
  currentFilteredStatus: StateList;
  filterPanelStatusLabel: string;
}>();

const emits = defineEmits<{
  (e: 'handleInput', value: StatusFilterValue): void;
  (e: 'handleRemove', value: string): void;
}>();
</script>

<style scoped lang="scss">
.status-select {
  ::v-deep .v-text-field__details,
  ::v-deep .v-select__selections .v-select__selection {
    display: none;
  }
}
.select-wrap {
  position: relative;

  .select-label {
    color: #616161;
    position: absolute;
    top: 16px;
    font-size: 16px;
  }
}
</style>
