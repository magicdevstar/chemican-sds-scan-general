<template>
  <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
    <v-card-title class="card-title">
      {{ $t(m.editHistory) }}
    </v-card-title>
    <v-card-text :class="{ 'disabled-section': !props.isActiveFeature }">
      <SdsEditHistoryEntry
        v-for="(entry, idx) in editHistories.sdsEditHistories"
        :key="idx"
        :entry="entry"
        :is-first="idx === 0"
        :is-last="idx === editHistories.sdsEditHistories.length - 1"
      />
    </v-card-text>

    <v-card-text v-if="!props.isActiveFeature">
      <div class="notice">
        {{ $t(m.noticeMessage) }}
      </div>
    </v-card-text>

    <v-card-text
      v-if="
        props.isActiveFeature && editHistories.sdsEditHistories.length === 0
      "
    >
      <div class="notice-empty">
        <v-divider class="mb-4"></v-divider>
        {{ $t(m.noticeEmpty) }}
      </div>
    </v-card-text>
  </v-card>
</template>

<script setup lang="ts">
import { PropType, computed } from 'vue';
import { defineMessages } from '@/lib/i18n';
import {
  SdsEditHistory,
  SdsEditHistoryDetail,
} from '@/interfaces/model/general/sds';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';
import SdsEditHistoryEntry from './SdsEditHistoryEntry.vue';

const props = defineProps({
  isActiveFeature: {
    type: Boolean,
    default: true,
  },
  sdsEditHistories: {
    type: Array as PropType<Array<SdsEditHistory>>,
    required: true,
    default: () => [],
  },
});

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  editHistory: '編集履歴',
  noticeMessage:
    '「SDS変更履歴表示オプション」を追加購入いただいたお客様がご利用になれる機能です。お求めの場合は、ケミカメニューバー右上の「お問い合わせ」からお問い合わせください。',
  noticeEmpty: '編集履歴がありません',
  exampleFirstName: '太郎',
  exampleLastName: '山田',
  exampleInsertValue: '株式会社ケミカン',
  exampleUpdateColumnName: 'ガスボンベ(gas)',
  exampleDeleteValue: '2-メトキシ-2-メチルプロパン(MTBE)',
});

const groupingRules: Record<string, { editEntities: string[] }> = {
  section1_manufacturer: {
    editEntities: ['section1_manufacturer'],
  },
  section1_importer: {
    editEntities: ['section1_importer'],
  },
  section3_material: {
    editEntities: ['section3_material', 'section3_cas'],
  },
  section8_acgih_material: {
    editEntities: ['section8_acgih_material', 'section8_acgih_cas'],
  },
  section8_dnel_dmel_material: {
    editEntities: ['section8_dnel_dmel_material', 'section8_dnel_dmel_cas'],
  },
  section8_jsoh_material: {
    editEntities: ['section8_jsoh_material', 'section8_jsoh_cas'],
  },
};

const actionOrder: Record<string, number> = {
  insert: 0,
  update: 1,
  delete: 2,
};

const editHistories = computed(() => {
  const { sdsEditHistories, isActiveFeature } = props;
  if (!isActiveFeature) {
    return {
      sdsEditHistories: [
        {
          uuid: '',
          sds_id: '',
          user: {
            uuid: '',
            first_name: String($t(m.exampleFirstName)),
            last_name: String($t(m.exampleLastName)),
            middle_name: '',
          },
          edited_at: '2025-01-01T12:00:00.000000',
          created_at: '2025-01-01T12:00:00.000000',
          updated_at: '2025-01-01T12:00:00.000000',
          details: [
            {
              uuid: '',
              sds_product: null,
              section: 1,
              edit_entity: 'section1_manufacturer',
              action: 'insert',
              column_name: String($t(sharedMessages.manufacturers).valueOf()),
              column_type: 'string',
              before_value: '',
              after_value: String($t(m.exampleInsertValue).valueOf()),
              value_prefix: '',
            },
            {
              uuid: '',
              sds_product: null,
              section: 1,
              edit_entity: 'section2_label',
              action: 'update',
              column_name: String($t(m.exampleUpdateColumnName).valueOf()),
              column_type: 'boolean',
              before_value: 'false',
              after_value: 'true',
              value_prefix: '',
            },
            {
              uuid: '',
              sds_product: null,
              section: 1,
              edit_entity: 'section8_acgih_material',
              action: 'delete',
              column_name: '',
              column_type: 'string',
              before_value: String($t(m.exampleDeleteValue).valueOf()),
              after_value: '',
              value_prefix: '',
            },
          ],
        },
      ],
    };
  }

  const newSdsEditHistories: Array<SdsEditHistory> = [];
  for (const history of sdsEditHistories) {
    const allDetails = history.details.reduce((acc, detail) => {
      acc[detail.uuid] = detail;
      return acc;
    }, {} as Record<string, SdsEditHistoryDetail>);

    // Edit history grouped by product
    const productGroupedEditHistories = history.details.reduce(
      (acc, detail) => {
        if (!detail.sds_product) {
          return acc;
        }
        const productId = detail.sds_product.id;
        acc[productId] = acc[productId] || [];
        acc[productId].push(detail);
        return acc;
      },
      {} as Record<string, Array<SdsEditHistoryDetail>>
    );

    // Process edit history by product
    for (const productId in productGroupedEditHistories) {
      const productDetails = productGroupedEditHistories[productId];

      // Group by edit entity
      const groupedEntityEditHistories = productDetails.reduce(
        (acc, detail) => {
          const editEntity = detail.edit_entity;
          acc[editEntity] = acc[editEntity] || [];
          acc[editEntity].push(detail);
          return acc;
        },
        {} as Record<string, Array<SdsEditHistoryDetail>>
      );

      // Process edit history based on grouping rules
      for (const editEntity in groupedEntityEditHistories) {
        if (!groupingRules[editEntity]) continue;

        const details = groupedEntityEditHistories[editEntity];
        const editEntities = groupingRules[editEntity].editEntities;

        // Process details with prefixes in actions other than update
        details.forEach((detail) => {
          if (
            !allDetails[detail.uuid] ||
            detail.action === 'update' ||
            !detail.value_prefix
          )
            return;

          const prefix = detail.value_prefix;
          // Process the details of the related editing entity
          editEntities.forEach((relatedEntity) => {
            const relatedDetails =
              groupedEntityEditHistories[relatedEntity] || [];
            relatedDetails.forEach((relatedDetail) => {
              if (
                relatedDetail.uuid !== detail.uuid &&
                relatedDetail.value_prefix === prefix
              ) {
                delete allDetails[relatedDetail.uuid];
              }
            });
          });
        });
      }
    }

    // Sort details by action and section
    const newDetails = Object.values(allDetails).sort((a, b) => {
      const actionDiff = actionOrder[a.action] - actionOrder[b.action];
      return actionDiff !== 0 ? actionDiff : a.section - b.section;
    });

    newSdsEditHistories.push({
      ...history,
      details: newDetails,
    });
  }

  return {
    sdsEditHistories: newSdsEditHistories,
  };
});
</script>

<style scoped lang="scss">
.card-title {
  font-size: 22px;
  font-weight: bold;
}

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

.section-card-title {
  display: flex;
  cursor: pointer;
}

.title-text {
  flex: 1 1 auto;
}
.section-closed {
  display: none;
}

.icon-wrapper {
  align-items: flex-start;
}

.opened-icon {
  transform: rotate(180deg);
}

.text-emphasize {
  font-size: 14px;
  font-weight: bold;
}

.breakable .v-list-item__title {
  white-space: pre-line;
  word-break: break-word;
}

.disabled-section {
  opacity: 0.2;
}

.notice {
  border: 1px solid #e53935;
  border-radius: 4px;
  padding: 16px;
  color: #e53935;
  font-size: 14px;
  line-height: 1.6;
  white-space: pre-line;
}
</style>
