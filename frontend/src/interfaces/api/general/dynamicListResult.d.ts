export interface DynamicListResultRequestBody {
  id: number;
  dynamic_list_id: number;
  sds_id: string;
  company_id: string;
  source: number;
  user_id: string | null;
  cause: string | null;
  note: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}
