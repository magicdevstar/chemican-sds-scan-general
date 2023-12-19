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
