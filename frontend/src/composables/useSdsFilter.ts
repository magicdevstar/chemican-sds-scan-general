import { DynamicList } from '@/interfaces/api/general/dynamicList';
import { User } from '@/interfaces/vuex/user';
import { computed, ref, onMounted, Ref } from 'vue';
import { StatusId } from '@/lib/enum';
import { type useTagComposable } from '@/composables/useTag';
import { useDepartmentComposable } from '@/composables/useDepartment';
import {
  SdsFiltersAndIncludes,
  UserSearchCriteria,
} from '@/interfaces/api/general/company';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.tc.bind(i18n);

export const SDS_FILTER_LOCAL_STORAGE_KEY = 'sdsesFilterParams';

export type SdsesFilterParams = {
  statusGroupId: string[];
  assigneeUsers: string[];
  tagIds: number[];
  departmentUuids: string[];
  dynamicListIds: number[];
  sdsName: string;
  productName: string;
  manufacturerName: string;
  productCode: string;
  revisedAtStartDate: string;
  revisedAtEndDate: string;
  createdAtStartDate: string;
  createdAtEndDate: string;
  isLatestOnly: boolean;
};

export type SdsesFilterParamsKeys = keyof SdsesFilterParams;
export type SdsesFilterParamsValue =
  | string
  | number
  | boolean
  | string[]
  | number[]
  | (string | number)[]
  | undefined;

const defaultValue: SdsesFilterParams = {
  statusGroupId: [], // Keep the status filter
  assigneeUsers: [], // Add a filter for the assignee user
  tagIds: [], //Add a filter for the tags
  departmentUuids: [], // Add a filter for the department
  dynamicListIds: [], // Add a filter for the dynamic list
  sdsName: '',
  productName: '',
  manufacturerName: '',
  productCode: '',
  revisedAtStartDate: '',
  revisedAtEndDate: '',
  createdAtStartDate: '',
  createdAtEndDate: '',
  isLatestOnly: false,
};

const selectableStatusList = StatusId.getDropdownOptions();

export const convertFilterParamsToRequest = (
  filterParams: SdsesFilterParams
): SdsFiltersAndIncludes => ({
  sds_name: filterParams.sdsName,
  product_name: filterParams.productName,
  manufacturer_name: filterParams.manufacturerName,
  product_code: filterParams.productCode,
  revised_at_start_date: filterParams.revisedAtStartDate,
  revised_at_end_date: filterParams.revisedAtEndDate,
  created_at_start_date: filterParams.createdAtStartDate,
  created_at_end_date: filterParams.createdAtEndDate,
  status_id_list: filterParams.statusGroupId.length
    ? selectableStatusList
        .filter((statusId) =>
          filterParams.statusGroupId.includes(statusId.groupId)
        )
        .map((statusId) => statusId.value)
    : StatusId.values(),
  user_id_list: filterParams.assigneeUsers,
  department_id_list: filterParams.departmentUuids,
  dynamic_list_id_list: filterParams.dynamicListIds,
  tag_id_list: filterParams.tagIds,
  is_latest_only: filterParams.isLatestOnly || false,
  //以下固定値
  has_product: true,
  has_section1: true,
  has_section2: false,
  has_section3: true,
  has_section8: false,
  has_section8_acgih: false,
  has_section8_jsoh: false,
  has_section8_dnel_dmel: false,
  has_section9: false,
  has_section14: true,
  has_section15: false,

  //要確認
  has_assistant_log_cannot_analysis: false,
  has_assistant_log_reconfirmation: false,
});

export const useSdsFilter = (
  companyUsers: Ref<User[]>,
  tags: ReturnType<typeof useTagComposable>['tags'],
  departments: ReturnType<typeof useDepartmentComposable>['companyDepartments'],
  dynamicList: Ref<Array<DynamicList>>
) => {
  //params
  const currentFilterParams = ref<SdsesFilterParams>({ ...defaultValue });
  const formFilterParams = ref<SdsesFilterParams>({ ...defaultValue });

  const updateFormFilterParam = (
    key: SdsesFilterParamsKeys,
    value: SdsesFilterParamsValue
  ) => {
    formFilterParams.value = {
      ...formFilterParams.value,
      [key]: value,
    };
  };

  const applyFormFilterParams = () => {
    currentFilterParams.value = formFilterParams.value;

    try {
      localStorage.setItem(
        SDS_FILTER_LOCAL_STORAGE_KEY,
        JSON.stringify(formFilterParams.value)
      );
    } catch (e) {
      // do not anything
    }
  };

  const applyFromMyFilter = (criteria: UserSearchCriteria) => {
    formFilterParams.value = {
      statusGroupId: criteria.criteria.statusGroupId ?? [],
      assigneeUsers: criteria.criteria.assigneeUsers ?? [],
      tagIds: criteria.criteria.tagIds ?? [],
      departmentUuids: criteria.criteria.departmentUuids ?? [],
      dynamicListIds: criteria.criteria.dynamicListIds ?? [],
      sdsName: criteria.criteria.sdsName ?? '',
      productName: criteria.criteria.productName ?? '',
      manufacturerName: criteria.criteria.manufacturerName ?? '',
      productCode: criteria.criteria.productCode ?? '',
      revisedAtStartDate: criteria.criteria.revisedAtStartDate ?? '',
      revisedAtEndDate: criteria.criteria.revisedAtEndDate ?? '',
      createdAtStartDate: criteria.criteria.createdAtStartDate ?? '',
      createdAtEndDate: criteria.criteria.createdAtEndDate ?? '',
      isLatestOnly: criteria.criteria.isLatestOnly ?? false,
    };
  };

  const userOptions = computed(() =>
    companyUsers.value.map((user) => ({
      value: user.uuid,
      title: [user.last_name, user.middle_name, user.first_name]
        .filter((text) => Boolean(text))
        .join(' ')
        .toLowerCase(),
    }))
  );

  const departmentOptions = computed(() =>
    departments.value.map((department) => ({
      value: department.uuid,
      title: department.name,
    }))
  );

  const tagOptions = computed(() =>
    tags.value.map((tag) => ({
      value: tag.id,
      title: tag.name,
    }))
  );

  const statusOptions = computed(() => {
    return Array.from(
      new Set(
        selectableStatusList.map((status) => ({
          value: status.groupId,
          title: $t(status.messageId),
          state: StatusId.getStatusFromStatusId(status.value),
        }))
      )
    );
  });

  const dynamicListOptions = computed(() => {
    return dynamicList.value.map((d) => ({
      value: d.id,
      title: d.name,
    }));
  });

  const hasFilterParams = computed(() =>
    Boolean(
      currentFilterParams.value.statusGroupId.length > 0 ||
        currentFilterParams.value.assigneeUsers.length > 0 ||
        currentFilterParams.value.tagIds.length > 0 ||
        currentFilterParams.value.departmentUuids.length > 0 ||
        currentFilterParams.value.dynamicListIds.length > 0 ||
        currentFilterParams.value.sdsName ||
        currentFilterParams.value.productName ||
        currentFilterParams.value.manufacturerName ||
        currentFilterParams.value.productCode ||
        currentFilterParams.value.revisedAtStartDate ||
        currentFilterParams.value.revisedAtEndDate ||
        currentFilterParams.value.createdAtStartDate ||
        currentFilterParams.value.createdAtEndDate ||
        currentFilterParams.value.isLatestOnly
    )
  );

  onMounted(() => {
    try {
      const savedFilterParams = localStorage.getItem(
        SDS_FILTER_LOCAL_STORAGE_KEY
      );

      if (savedFilterParams) {
        const params = {
          //過去のデータがどうなってるかわからないので念の為defaultを入れる
          ...defaultValue,
          ...JSON.parse(savedFilterParams),
        };
        currentFilterParams.value = params;
        formFilterParams.value = params;
      }
    } catch (error) {
      //do not anything
    }
  });

  return {
    currentFilterParams,
    formFilterParams,
    updateFormFilterParam,
    applyFormFilterParams,
    userOptions,
    departmentOptions,
    tagOptions,
    statusOptions,
    dynamicListOptions,
    hasFilterParams,
    applyFromMyFilter,
  };
};

export type UseSdsFilter = ReturnType<typeof useSdsFilter>;
