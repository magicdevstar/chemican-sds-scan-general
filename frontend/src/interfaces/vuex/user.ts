import { Department } from '@/interfaces/model/general/department';
import { Permission } from '@/views/composables/main/general/usePermission';

export interface User {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  phone: string;
  departments: Department[];
  position: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  role: {
    id: string;
    name: string;
    permissions: {
      id: Permission;
      name: string;
    }[];
  };
  created_at: string | null;
}
