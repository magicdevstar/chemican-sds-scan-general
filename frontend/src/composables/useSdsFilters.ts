import {
  SdsAttributeIncludes,
  SdsFilters,
} from '@/interfaces/api/general/company';
import { StatusId } from '@/lib/enum';
import { FilterCriteria } from '@/lib/filterCriteria';
import { ref, Ref } from 'vue';

export const useSdsFilters = (
  keywordList
): {
  getSdsFilters: (overrides?: SdsFilters) => SdsFilters;
  getSdsIncludes: (overrides?: SdsAttributeIncludes) => SdsAttributeIncludes;
  filterCriteria: Ref<FilterCriteria>;
} => {
  const allStatusIdList = StatusId.values();
  const selectableStatusList: Array<StatusId> = StatusId.getDropdownOptions();

  const filterCriteria: Ref<FilterCriteria> = ref({
    statusGroupId: [], // Keep the status filter
    uploadUsers: [], // Add a filter for the upload user
    tags: [], //Add a filter for the tags
    departments: [], // Add a filter for the department
    sdsName: '',
    productName: '',
    revisedAtStartDate: '',
    revisedAtEndDate: '',
    createdAtStartDate: '',
    createdAtEndDate: '',
    isLatestOnly: false,
  });

  const getSdsFilters = (overrides?: SdsFilters): SdsFilters => {
    return {
      keyword_list: keywordList.value,
      status_id_list: filterCriteria.value.statusGroupId.length
        ? selectableStatusList
            .filter((statusId) =>
              filterCriteria.value.statusGroupId.includes(statusId.groupId)
            )
            .map((statusId) => statusId.value)
        : allStatusIdList,
      user_id_list: filterCriteria.value.uploadUsers.length
        ? filterCriteria.value.uploadUsers
        : [],
      tag_id_list: filterCriteria.value.tags.length
        ? filterCriteria.value.tags.map((tag) => tag.id)
        : [],
      department_id_list: filterCriteria.value.departments.map((d) => d.uuid),
      sds_name: filterCriteria.value.sdsName,
      product_name: filterCriteria.value.productName,
      revised_at_start_date: filterCriteria.value.revisedAtStartDate,
      revised_at_end_date: filterCriteria.value.revisedAtEndDate,
      created_at_start_date: filterCriteria.value.createdAtStartDate,
      created_at_end_date: filterCriteria.value.createdAtEndDate,
      is_latest_only: filterCriteria.value.isLatestOnly,
      ...(overrides || {}),
    };
  };

  const getSdsIncludes = (
    overrides?: SdsAttributeIncludes
  ): SdsAttributeIncludes => {
    return {
      has_product: true,
      has_section1: false,
      has_section2: false,
      has_section3: true,
      has_section8: false,
      has_section8_acgih: false,
      has_section8_jsoh: false,
      has_section8_dnel_dmel: false,
      has_section9: false,
      has_section14: true,
      has_section15: false,
      has_assistant_log_cannot_analysis: false,
      ...(overrides || {}),
    };
  };

  return {
    getSdsFilters,
    getSdsIncludes,
    filterCriteria,
  };
};
