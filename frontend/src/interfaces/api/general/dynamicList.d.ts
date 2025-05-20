import { SortState } from '@/composables/useSds';

export interface GetDynamicLists {
  total: number;
  items: Array<DynamicList>;
}

export interface VersionDetail {
  version_name: string;
  update_content: string | null;
  updated_user_name: string | null;
  updated_at: string;
}

export interface GetDynamicList {
  id: number;
  name: string;
  description: string;
  created_by: string;
  total: number;
  last_count: number;
  updated_at: string;
}

export interface DynamicList {
  id: number;
  name: string;
  description: string;
  created_by: string;
  total: number;
  last_count: number;
  updated_at: string;
  version_updated_at: string | null;
  version_details: VersionDetail[];
}

export type CreateDynamicListRequestBody = {
  law_regulation_ids: string[];
  extraction_targets: string[];
  title: string;
  description: string;
  dbt_types?: string[];
  law_ids?: number[];
  regulation_ids?: number[];
};

export type RequestDynamicListRequestBody = {
  company_name: string;
  description: string;
  law_regulation_text: string[];
};

export type GetDynamicListResultsRequestBody = {
  sortState?: SortState;
  keyword_list?: Array<string>;
  pdf_name?: string;
  product_name?: string;
  note?: string;
  cause?: string;
  revised_at_start_date?: string;
  revised_at_end_date?: string;
  created_at_start_date?: string;
  created_at_end_date?: string;
  updated_at_start_date?: string;
  updated_at_end_date?: string;
  user_id_list?: Array<string>;
  tag_id_list?: Array<number>;
  department_id_list?: Array<string>;
  is_new_checklist?: boolean;
  is_new_sds?: boolean;
};
