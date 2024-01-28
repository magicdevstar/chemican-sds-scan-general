import { Department } from '@/interfaces/model/general/department';

export interface User {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  phone: string;
  department: string;
  departments: Department[];
  position: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  created_at: string | null;
}
