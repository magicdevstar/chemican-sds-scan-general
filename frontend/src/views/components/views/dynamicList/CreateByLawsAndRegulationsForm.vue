<template>
  <div>
    <div class="d-flex" v-if="step === 2">
      <div class="select-area">
        <div class="mb-6">対象法令 / 細則を選択してください</div>
        <v-autocomplete
          :rules="[requiredSelection]"
          :items="lawRegulationList"
          v-model="form.lawRegulationIds"
          deletable-chips
          outlined
          dense
          label=""
          multiple
          placeholder="該当法令なし"
          clearable
        />
      </div>
      <div class="arrow-area" v-if="form.lawRegulationIds.length > 0">
        <svg width="12" height="24" viewBox="0 0 12 24" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M0 24L12 12L0 0V24Z" fill="#0F8277"/>
        </svg>
      </div>
      <div class="checkbox-area" v-if="form.lawRegulationIds.length > 0">
        <div class="mb-6">詳細条件を選択してください</div>
        <div>
          <v-checkbox v-model="form.extractionTargets" value="section3Cas" multiple v-if="includesShowSection3Cas(form.lawRegulationIds)" :label="extractionTargetText['section3Cas']" dense hide-details />
          <v-checkbox v-model="form.extractionTargets" value="section3Material" multiple v-if="includesShowSection3Material(form.lawRegulationIds)" :label="extractionTargetText['section3Material']" dense hide-details />
          <v-checkbox v-model="form.extractionTargets" value="section15" multiple :label="extractionTargetText['section15']" dense hide-details />
        </div>
      </div>
    </div>
    <div v-if="step === 3">
      <div class="input-area">
        <div class="mb-6">タイトルと概要を記入してください</div>
        <div>
          <div class="text-subtitle-1 black--text font-weight-bold">タイトル</div>
          <v-text-field
            v-model="form.title"
            :rules="[required]"
            outlined
            dense
            background-color="#F5F5F5"
            placeholder="タイトルを入力...">
          </v-text-field>
        </div>
        <div>
          <div class="text-subtitle-1 black--text font-weight-bold">概要</div>
          <v-textarea
            v-model="form.description"
            :rules="[required]"
            outlined
            dense
            background-color="#F5F5F5"
            placeholder="概要を入力...">
          </v-textarea>
        </div>
      </div>
    </div>
    <div v-if="step === 4">
      <div class="mb-6">「実行する」をクリックすると、以下の項目でチェックリストを作成します。</div>
      <div class="d-flex mb-6">
        <div class="law-regulation-area">
          <div class="text-subtitle-1 black--text font-weight-bold">対象法令 / 細則</div>
          <div>
            <ul class="px-1">
              <li v-for="lawRegulationId in form.lawRegulationIds" :key="lawRegulationId">
                {{ getLawRegulationText(lawRegulationId) }}
              </li>
            </ul>
          </div>
        </div>
        <div class="extraction-target-area">
          <div class="text-subtitle-1 black--text font-weight-bold">詳細条件</div>
          <div>
            <ul class="px-1">
              <li v-for="target in form.extractionTargets" :key="target">{{ extractionTargetText[target] }}</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="mb-6">
        <div class="text-subtitle-1 black--text font-weight-bold">タイトル</div>
        <div>{{ form.title }}</div>
      </div>
      <div class="mb-6">
        <div class="text-subtitle-1 black--text font-weight-bold">概要</div>
        <div class="description">{{ form.description }}</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { LawId, RegulationId } from '@/lib/enum';
import { required, requiredSelection } from '@/lib/rule';
import { computed, watch } from 'vue';

export type LawsAndRegulationsForm = {
  lawRegulationIds: string[];
  extractionTargets: ('section3Cas' | 'section3Material' | 'section15')[];
  title: string;
  description: string;
};

const props = defineProps<{
  step: number;
  form: LawsAndRegulationsForm
}>();

watch(() => props.form.lawRegulationIds, (newValue) => {
  // 法令の選択状態が変化したら表示しないチェックボックスの選択状態を解除する
  if (!includesShowSection3Cas(newValue)) {
    props.form.extractionTargets = props.form.extractionTargets.filter((target) => target !== 'section3Cas');
  }
  if (!includesShowSection3Material(newValue)) {
    props.form.extractionTargets = props.form.extractionTargets.filter((target) => target !== 'section3Material');
  }
  if (newValue.length === 0) {
    props.form.extractionTargets = [];
  }
});


const getLawText = (lawId: number) => {
  const law = LawId.fromId(lawId);
  return law.textJp.includes(' ; ') ? law.textJp.split(' ; ')[1] : law.textJp;
};
const getRegulationText = (regulationId: number) => {
  const regulation = RegulationId.fromId(regulationId);
  return regulation.textJp.includes(' ; ') ? regulation.textJp.split(' ; ')[1] : regulation.textJp;
};
const joinLawRegulationText = (lawText: string, regulationText: string) => {
  return `${lawText}: ${regulationText}`;
};
const getLawRegulationText = (lawRegulationId: string) => {
  const [lawId, regulationId] = lawRegulationId.split('-').map(Number);
  return joinLawRegulationText(getLawText(lawId), getRegulationText(regulationId));
};

const extractionTargetText = {
  section3Cas: '3章 CAS番号から抽出',
  section3Material: '3章 物質名称から抽出',
  section15: '15章 細則に該当するものを抽出',
} as const;
const lawRegulationList = computed(() => {
  const lawRegulationMap = new Map<number, { showAll?: boolean; regulationIds: number[]}>();
  // 化審法
  lawRegulationMap.set(100000000, {
    regulationIds: [
      200000005, 200000007, 200000008, 200000009, 200000010,
      200000011, 200000000, 200000001, 200000002, 200000003,
      200000004, 200000006,
    ]
  });
  // 化管法
  lawRegulationMap.set(100010000, {
    regulationIds: [
      200010005, 200010007, 200010008, 200010009, 200010010,
      200010011, 200010000, 200010001, 200010002, 200010003,
      200010004, 200010006,
    ]
  });
    // 安衛法 | 労安法
  lawRegulationMap.set(100020000, {
    regulationIds: [
      200020031, 300020000, 300020001, 300020002, 300020006,
      300020005, 200020016, 300020011, 300020010, 300020009,
      300020008, 300020007, 200020004, 300020003, 300020004,
      300020012, 200020000, 200020001, 200020002, 200020003,
      200020005, 200020006, 200020007, 200020008, 200020009,
      200020010, 200020011, 200020012, 200020013, 200020014,
      200020015, 200020017, 200020018, 200020019, 200020020,
      200020021, 200020022, 200020023, 200020024, 200020025,
      200020026, 200020027, 200020028, 200020029, 200020030,
    ]
  });
  // 毒劇法 全て あり
  lawRegulationMap.set(100030000, {
    showAll: true,
    regulationIds: [
      200030000, 200030001, 200030002, 200030003, 200030004,
      200030005, 200030006, 200030007, 200030008, 200030009,
      200030010, 200030011, 200030012,
    ]
  });
  // 消防法 全て あり
  lawRegulationMap.set(100040000, {
    showAll: true,
    regulationIds:[
      400040009, 400040006, 400040007, 400040008, 500040000,
      200040008, 200040000, 200040001, 200040002, 200040003,
      200040004, 200040005, 200040007, 200040009, 200040010,
      200040011, 200040012, 200040014, 500040001, 300040001,
      300040002, 300040003, 300040004, 300040005, 300040000,
      400040000, 400040001, 400040002, 400040003, 400040004,
      400040005,
    ]
  });
  // 外為法 全て あり
  lawRegulationMap.set(100050000, {
    showAll: true,
    regulationIds: [
      200050000, 200050001,
    ]
  });
  // オゾン層保護法 全て あり
  lawRegulationMap.set(100060000, {
    showAll: true,
    regulationIds: [
      200060001, 200060000,
    ]
  });
  // 大気汚染防止法 全て あり
  lawRegulationMap.set(100070000, {
    showAll: true,
    regulationIds: [
      200070001, 200070000, 200070002, 200070003, 200070004,
      200070005, 200070006, 200070007, 200070008, 200070009,
      200070010,
    ]
  });
  // 水質汚濁防止法 全て あり
  lawRegulationMap.set(100080000, {
    showAll: true,
    regulationIds: [
      200080004, 200080005, 200080000, 200080001, 200080002,
      200080003,
    ]
  });
  // 土壌汚染対策法
  lawRegulationMap.set(100090000, {
    regulationIds: [
      200090000, 200090001, 200090002, 200090003,
    ]
  });
  // 食品衛生法 全て あり
  lawRegulationMap.set(100100000, {
    showAll: true,
    regulationIds: [
      200100002, 200100007, 200100006, 200100005, 200100004,
      200100003, 200100000, 200100001,
    ]
  });
  // 海洋汚染防止法
  lawRegulationMap.set(100110000, {
    regulationIds: [
      200110000,
    ]
  });
  // 航空法 全て あり
  lawRegulationMap.set(100130000, {
    showAll: true,
    regulationIds: [
      200130002, 200130006, 200130001, 200130000, 200130009,
      200130008, 200130005, 200130004, 200130003, 300130000,
      200130007,
    ]
  });
  // 港則法
  lawRegulationMap.set(100140000, {
    regulationIds: [
      200140000,
    ]
  });
  // 廃棄物処理法 | 廃掃法 全て あり
  lawRegulationMap.set(100150000, {
    showAll: true,
    regulationIds: [
      200150000, 200150001,
    ]
  });
  // 家庭用品規制法 全て あり
  lawRegulationMap.set(100170000, {
    showAll: true,
    regulationIds: [
      200170001, 200170000,
    ]
  });
  // 水道法
  lawRegulationMap.set(100230000, {
    regulationIds: [
      200230000,
    ]
  });
  // 下水道法
  lawRegulationMap.set(100240000, {
    regulationIds: [
      200240000,
    ]
  });
  // 労働基準法
  lawRegulationMap.set(100250000, {
    regulationIds: [
      200250000
    ]
  });

  return Array.from(lawRegulationMap).map(([lawId, data]) => {
    const array: { value: string, text: string }[] = [];
    if (data.showAll) {
      array.push({
        value: `${lawId}-all`,
        text: joinLawRegulationText(getLawText(lawId), '全て'),
      });
    }
    data.regulationIds.forEach((regulationId) => {
      array.push({
        value: `${lawId}-${regulationId}`,
        text: joinLawRegulationText(getLawText(lawId), getRegulationText(regulationId)),
      });
    });
    return array;
  }).flat(1);
});

const showSection3Cas = [
  '100000000-200000008', '100000000-200000000', '100000000-200000001', '100000000-200000002', '100000000-200000003',
  '100010000-200010010', '100010000-200010011', '100020000-200020016', '100020000-200020004', '100020000-200020002',
  '100020000-200020003', '100020000-200020005', '100020000-200020006', '100020000-200020007', '100020000-200020008',
  '100020000-200020009', '100020000-200020010', '100020000-200020014', '100020000-200020025', '100020000-200020027',
  '100020000-200020028', '100030000-all', '100040000-all',
];
const showSection3Material = [
  '100000000-200000008', '100000000-200000000', '100000000-200000001', '100000000-200000002', '100000000-200000003',
  '100010000-200010010', '100010000-200010011', '100020000-200020016', '100020000-200020004', '100020000-200020002',
  '100020000-200020003', '100020000-200020005', '100020000-200020006', '100020000-200020007', '100020000-200020008',
  '100020000-200020009', '100020000-200020010', '100020000-200020025', '100020000-200020027', '100020000-200020028',
  '100030000-all', '100040000-all',
];
const includesShowSection3Cas = (lawRegulationIds: string[]): boolean => {
  return lawRegulationIds.some((lawRegulationId) => showSection3Cas.includes(`${lawRegulationId}`));
};
const includesShowSection3Material = (lawRegulationIds: string[]): boolean => {
  return lawRegulationIds.some((lawRegulationId) => showSection3Material.includes(`${lawRegulationId}`));
};
</script>

<style scoped lang="scss">
.select-area {
  width: 280px;
}
.arrow-area {
  margin-left: 20px;
  margin-right: 20px;
  svg {
    margin-top: 52px;
  }
}
.checkbox-area {
  .v-input--checkbox:first-child {
    margin-top: 0;
    padding-top: 0;
  }
}

.law-regulation-area, .extraction-target-area {
  flex-basis: 50%;
}

.description {
  height: 130px;
  overflow-y: auto;
  white-space: pre-wrap;
}
</style>
