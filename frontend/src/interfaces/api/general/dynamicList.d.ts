export interface GetDynamicLists {
  total: number;
  items: Array<DynamicList>;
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
}

export type CreateDynamicListRequestBody = {
  law_regulation_ids: string[];
  extraction_targets: string[];
  title: string;
  description: string;
};

export type RequestDynamicListRequestBody = {
  company_name: string;
  description: string;
  law_regulation_text: string[];
};
