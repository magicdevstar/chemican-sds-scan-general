<template>
	<v-form
		:value="isValid"
		@input="updateIsValid"
		ref="form"
	>
		<v-container class="px-5">
			<v-row>
				<v-col cols="12">
					<v-select
						:readonly="!isEditing"
						:value="applicable"
						@input="updateApplicable"
						:items="section15TypeList"
						label="Type"
						outlined
						class="sds-input"
						data-cy="sds__section15--new-applicable"
					/>
					<v-autocomplete
						:items="section15List"
						:value="parseSection15(
							lawId,
							regulation1Id,
							regulation2Id,
							regulation3Id,
							regulation4Id,
							regulation5Id,
						)"
						@input="updateLawAndRegulation"
						:rules=[required]
						return-object
						item-value="value"
						item-text="text"
						name="law"
						label="法令"
						hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
						outlined
						:search-input.sync="newSearchValue"
						@change="newSearchValue = ''"
						class="sds-input"
						data-cy="sds__section15--new-law"
					/>
				</v-col>
			</v-row>
		</v-container>
	</v-form>
</template>

<script setup lang="ts">
import {
	onMounted,
	ref,
} from 'vue';

import {
	section15TypeList,
	section15List,
} from '@/lib/formItem';
import {
	required,
} from '@/lib/rule';

const props = defineProps({
	isValid: {
		type: Boolean,
		required: true,
	},
	isEditing: {
		type: Boolean,
		required: true,
	},
	lawId: {
		type: Number,
		required: true,
	},
	applicable: {
		type: Boolean,
		required: true,
	},
	regulation1Id: {
		type: Number,
		required: true,
	},
	regulation2Id: {
		type: Number,
		required: true,
	},
	regulation3Id: {
		type: Number,
		required: true,
	},
	regulation4Id: {
		type: Number,
		required: true,
	},
	regulation5Id: {
		type: Number,
		required: true,
	},
});

const form = ref<any | null>(null);
const newSearchValue = ref<string>('');

const emits = defineEmits<{
	(e: 'update:isValid', data: boolean): void;
	(e: 'update:applicable', data: boolean): void;
	(e: 'update:lawId', data: number): void;
	(e: 'update:regulation1Id', data: number): void;
	(e: 'update:regulation2Id', data: number): void;
	(e: 'update:regulation3Id', data: number): void;
	(e: 'update:regulation4Id', data: number): void;
	(e: 'update:regulation5Id', data: number): void;
}>();

const updateLawAndRegulation = (e: {
	value: string,
	text: string,
	lawId: number,
	regulation1Id: number,
	regulation2Id: number,
	regulation3Id: number,
	regulation4Id: number,
	regulation5Id: number,
}): void => {
	console.log(e);
	emits('update:lawId', e.lawId)
	emits('update:regulation1Id', e.regulation1Id)
	emits('update:regulation2Id', e.regulation2Id)
	emits('update:regulation3Id', e.regulation3Id)
	emits('update:regulation4Id', e.regulation4Id)
	emits('update:regulation5Id', e.regulation5Id)
};

const parseSection15 = (
	lawId: number,
	regulation1Id: number,
	regulation2Id: number,
	regulation3Id: number,
	regulation4Id: number,
	regulation5Id: number,
): string => {
	const result = section15List.find((e) => {
		return e.lawId == lawId
			&& e.regulation1Id == regulation1Id
			&& e.regulation2Id == regulation2Id
			&& e.regulation3Id == regulation3Id
			&& e.regulation4Id == regulation4Id
			&& e.regulation5Id == regulation5Id
	});
	return result?.value ?? '';
};

const updateIsValid = (e: boolean): void => {
	emits('update:isValid', e);
};

const updateApplicable = (e: boolean): void => {
	emits('update:applicable', e);
};

onMounted((): void => {
	if (form.value) {
		form.value.validate();
	}
});
</script>
