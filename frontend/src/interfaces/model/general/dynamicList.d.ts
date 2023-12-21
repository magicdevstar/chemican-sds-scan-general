export interface DynamicList {
  id: number;
  name: string;
  description: string;
  created_by: string;
  total: number;
  last_count: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface DynamicListResult {
  id: number;
  sds_id: string;
  user_id: string;
  company_id: string;
  created_by: string;
  dynamic_list_id: number;
  source: number;
  note: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}
