import { Department } from '@/interfaces/model/general/department';
import { Permission } from '@/composables/usePermission';
import { Locale } from './language';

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
  tfa_phone_number?: string | null;
  hashed_password: string;
  locale: Locale;
};

export type UserShowResponse = Omit<UserResponse, 'hashed_password'>;
export type CompanyUserResponse = UserShowResponse & {
  two_factor_enabled: boolean;
  sms_code_enabled: boolean;
  totp_enabled: boolean;
  backup_code_enabled: boolean;
};

export interface UserUpdateRequestBody {
  first_name: string;
  last_name: string;
  middle_name: string;
  phone: string;
  is_subscribe: boolean;
  departments: string[];
  position: string;
}

export type UserUpdateResponse = Omit<UserResponse, 'hashed_password'>;

export type CompanyUsersShowResponse = CompanyUserResponse[];

export type CreatedUser = {
  first_name: string;
  last_name: string;
  middle_name: string;
  departments: Department[];
};
