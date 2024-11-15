export interface VersionDetail {
  version_name: string;
  update_content: string | null;
  updated_company_name: string | null;
  updated_user_name: string | null;
  updated_at: string;
}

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
  version_details: VersionDetail[];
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
