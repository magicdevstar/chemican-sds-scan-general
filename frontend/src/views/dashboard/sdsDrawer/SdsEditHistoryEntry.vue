<template>
  <div class="entry">
    <v-divider v-if="props.isFirst" class="mb-4"></v-divider>

    <div class="entry-header">
      <span v-if="locale === 'ja-JP'" class="entry-user black--text"
        >{{ props.entry.user.last_name }}
        {{ props.entry.user.first_name }}</span
      >
      <span v-else class="entry-user"
        >{{ props.entry.user.first_name }}
        {{ props.entry.user.last_name }}</span
      >
      <span class="entry-date">{{
        formatToDateTime(props.entry.edited_at)
      }}</span>
    </div>
    <v-list dense>
      <v-list-item v-for="(detail, i) in props.entry.details" :key="i">
        <v-list-item-icon class="entry-icon">
          <v-icon :color="iconAndColorMapping[detail.action].color">{{
            iconAndColorMapping[detail.action].icon
          }}</v-icon>
        </v-list-item-icon>
        <v-list-item-content v-if="locale === 'ja-JP'" class="breakable">
          <v-list-item-title v-if="detail.action === 'insert'">
            <span v-if="!generateEditHistoryDetailTarget(detail)">
              <span class="text-emphasize">{{
                generateEditHistoryDetailTitle(detail)
              }}</span
              >に<span class="text-emphasize">{{
                generateEditHistoryDetailText(detail)
              }}</span
              >を追加しました。</span
            >
            <span v-else>
              <span class="text-emphasize">{{
                generateEditHistoryDetailTitle(detail)
              }}</span
              >の<span class="text-emphasize">{{
                generateEditHistoryDetailTarget(detail)
              }}</span
              >に<span class="text-emphasize">{{
                generateEditHistoryDetailText(detail)
              }}</span
              >を追加しました。</span
            >
          </v-list-item-title>
          <v-list-item-title v-if="detail.action === 'update'"
            ><span class="text-emphasize">{{
              generateEditHistoryDetailTitle(detail)
            }}</span
            >の<span class="text-emphasize">{{
              generateEditHistoryDetailTarget(detail)
            }}</span
            >を<span class="text-emphasize">{{
              generateEditHistoryDetailText(detail)
            }}</span
            >に変更しました。</v-list-item-title
          >
          <v-list-item-title v-if="detail.action === 'delete'"
            ><span class="text-emphasize">{{
              generateEditHistoryDetailTitle(detail)
            }}</span
            ><span v-if="!isGroupingDeleteEntity(detail)">から</span
            ><span class="text-emphasize"
              >{{ generateEditHistoryDetailTarget(detail) }}
              {{ generateEditHistoryDetailText(detail) }}</span
            >を削除しました。</v-list-item-title
          >
        </v-list-item-content>
        <v-list-item-content v-else class="breakable">
          <v-list-item-title v-if="detail.action === 'insert'">
            <span v-if="!generateEditHistoryDetailTarget(detail)"
              >Added
              <span class="text-emphasize">{{
                generateEditHistoryDetailText(detail)
              }}</span>
              in
              <span class="text-emphasize">{{
                generateEditHistoryDetailTitle(detail)
              }}</span
              >.</span
            >
            <span v-else
              >Added {{ generateEditHistoryDetailText(detail) }} to
              <span class="text-emphasize">{{
                generateEditHistoryDetailTarget(detail)
              }}</span>
              in
              <span class="text-emphasize">{{
                generateEditHistoryDetailTitle(detail)
              }}</span
              >.</span
            >
          </v-list-item-title>
          <v-list-item-title v-if="detail.action === 'update'"
            >Updated
            <span class="text-emphasize">{{
              generateEditHistoryDetailTarget(detail)
            }}</span>
            in
            <span class="text-emphasize">{{
              generateEditHistoryDetailTitle(detail)
            }}</span>
            to
            <span class="text-emphasize">{{
              generateEditHistoryDetailText(detail)
            }}</span
            >.
          </v-list-item-title>
          <v-list-item-title v-if="detail.action === 'delete'"
            >Removed
            <span class="text-emphasize">{{
              generateEditHistoryDetailText(detail)
            }}</span>
            from
            <span class="text-emphasize">{{
              generateEditHistoryDetailTarget(detail)
            }}</span>
            in
            <span class="text-emphasize">{{
              generateEditHistoryDetailTitle(detail)
            }}</span
            >.
          </v-list-item-title>
        </v-list-item-content>
      </v-list-item>
    </v-list>
    <v-divider v-if="!props.isLast"></v-divider>
  </div>
</template>

<script setup lang="ts">
import { PropType, computed } from 'vue';
import { defineMessages } from '@/lib/i18n';
import {
  SdsEditHistory,
  SdsEditHistoryDetail,
} from '@/interfaces/model/general/sds';
import { store } from '@/store/index';
import { readUserLocale } from '@/store/main/getters';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import { formatToDateTime } from '@/utils/datetime';
import {
  groupingRules,
  groupingDeleteEntities,
} from '@/lib/sds-edit-history/rule';
import sharedMessages from '@/lib/shared-messages';

const props = defineProps({
  entry: {
    type: Object as PropType<SdsEditHistory>,
    required: true,
  },
  isFirst: {
    type: Boolean,
    default: false,
  },
  isLast: {
    type: Boolean,
    default: false,
  },
});

const $t = i18n.t.bind(i18n);
const locale = computed(() => readUserLocale(store));

const m = defineMessages({
  sdsSection1Manufacturer: '1.化学品及び会社情報(製造者)',
  sdsSection1Importer: '1.化学品及び会社情報(輸入者・販売者)',
  sdsSection2: '2.危険有害性の要約',
  sdsSection2Label: '2.GHSラベル',
  sdsSection3: '3.組成及び成分情報',
  sdsSection8: '8.曝露限界値',
  sdsSection8Acgih: '8.曝露限界値(ACGIH・ACGIH OEL)',
  sdsSection8DnelDmel: '8.曝露限界値(DNEL・DMEL)',
  sdsSection8Jsoh:
    '8.曝露限界値(日本産業衛生学会（産衛学会） ; Japanese Society of Occupational Health（JSOH）、OEL)',
  sdsSection9: '9.物理的及び化学的性質',
  sdsSection9BoilingPoint: '9.物理的及び化学的性質(沸点)',
  sdsSection9FlashPoint: '9.物理的及び化学的性質(引火点)',
  sdsSection14: '14.輸送上の注意',
  sdsSection15: '15.適用法令',
  booleanOn: '有効',
  booleanNotApplicable: '該当しない',
});

const iconAndColorMapping: Record<string, { icon: string; color: string }> = {
  insert: {
    icon: 'mdi-plus',
    color: '#576EE5',
  },
  update: {
    icon: 'mdi-pencil-box-outline',
    color: 'primary',
  },
  delete: {
    icon: 'mdi-delete-forever-outline',
    color: 'error',
  },
};

const messageMapping = {
  section1_manufacturer: $t(m.sdsSection1Manufacturer),
  section1_importer: $t(m.sdsSection1Importer),
  section2: $t(m.sdsSection2),
  section2_label: $t(m.sdsSection2Label),
  section2_hazard: $t(m.sdsSection2),
  section3: $t(m.sdsSection3),
  section3_material: $t(m.sdsSection3),
  section3_cas: $t(m.sdsSection3),
  section8: $t(m.sdsSection8),
  section8_acgih: $t(m.sdsSection8Acgih),
  section8_acgih_material: $t(m.sdsSection8Acgih),
  section8_acgih_cas: $t(m.sdsSection8Acgih),
  section8_dnel_dmel: $t(m.sdsSection8DnelDmel),
  section8_dnel_dmel_material: $t(m.sdsSection8DnelDmel),
  section8_dnel_dmel_cas: $t(m.sdsSection8DnelDmel),
  section8_jsoh: $t(m.sdsSection8Jsoh),
  section8_jsoh_material: $t(m.sdsSection8Jsoh),
  section8_jsoh_cas: $t(m.sdsSection8Jsoh),
  section9: $t(m.sdsSection9),
  section9_boiling_point: $t(m.sdsSection9BoilingPoint),
  section9_flash_point: $t(m.sdsSection9FlashPoint),
  section14: $t(m.sdsSection14),
  section15: $t(m.sdsSection15),
};

const booleanRules = {
  section15: {
    applicable: {
      true: $t(sharedMessages.applicable),
      false: $t(m.booleanNotApplicable),
    },
  },
};

const generateEditHistoryDetailTitle = (detail: SdsEditHistoryDetail) => {
  return messageMapping[detail.edit_entity as keyof typeof messageMapping];
};

const generateEditHistoryDetailTarget = (detail: SdsEditHistoryDetail) => {
  if (detail.action === 'delete') {
    return '';
  }
  if (detail.action === 'insert' && groupingRules[detail.edit_entity]) {
    return '';
  }
  return detail.column_name ?? '';
};

const generateEditHistoryDetailText = (detail: SdsEditHistoryDetail) => {
  if (detail.action === 'delete') {
    if (groupingRules[detail.edit_entity]) {
      return detail.value_prefix;
    }
    return detail.before_value;
  }
  if (detail.action === 'insert' && groupingRules[detail.edit_entity]) {
    return detail.value_prefix;
  }

  if (detail.column_type === 'boolean') {
    if (booleanRules[detail.edit_entity as keyof typeof booleanRules]) {
      const rule =
        booleanRules[detail.edit_entity as keyof typeof booleanRules];
      if (rule[detail.raw_column_name as keyof typeof rule]) {
        const value = rule[detail.raw_column_name as keyof typeof rule];
        return value[detail.after_value as keyof typeof value];
      }
    }
    return detail.after_value === 'true' ? $t(m.booleanOn) : $t(sharedMessages.disabled);
  }
  if (detail.value_prefix && detail.value_prefix !== detail.after_value) {
    return `${detail.value_prefix} - ${detail.after_value}`;
  }
  return detail.after_value;
};

const isGroupingDeleteEntity = (detail: SdsEditHistoryDetail) => {
  return groupingDeleteEntities.includes(detail.edit_entity);
};
</script>

<style scoped lang="scss">
.entry-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.entry:not(:first-of-type) {
  margin-top: 16px;
}

.entry-icon {
  margin-right: 6px !important;
}

.entry-user {
  font-weight: bold;
  font-size: 18px;
}

.entry-date {
  font-size: 14px;
  color: #757575;
}

.text-emphasize {
  font-size: 14px;
  font-weight: bold;
}

.breakable .v-list-item__title {
  white-space: pre-line;
  word-break: break-word;
}
</style>
