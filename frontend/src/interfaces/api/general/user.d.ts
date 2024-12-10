import { Department } from '@/interfaces/model/general/department';
import { Permission } from '@/composables/usePermission';

export type Role = {
  id: number;
  name: string;
  permissions: {
    id: Permission;
    name: string;
  }[];
};

export type UserResponse = {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  phone: string;
  department: string;
  departments: {
    uuid: string;
    name: string;
  }[];
  position: string;
  company_id: string;
  is_active: boolean;
  is_subscribe: boolean;
  role_id: number;
  role: Role;
  created_at: string | null;
  updated_at: string | null;
  deleted_at: string | null;
  is_tfa?: boolean;
  is_sms?: boolean;
  tfa_phone_number?: string | null;
  hashed_password: string;
};

export type UserShowResponse = Omit<UserResponse, 'hashed_password'>;

export interface UserUpdateRequestBody {
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  phone: string;
  is_subscribe: boolean;
  departments: string[];
  position: string;
}

export type UserUpdateResponse = Omit<UserResponse, 'hashed_password'>;

export type CompanyUsersShowResponse = UserShowResponse[];

export type CreatedUser = {
  first_name: string;
  last_name: string;
  middle_name: string;
  departments: Department[];
};
