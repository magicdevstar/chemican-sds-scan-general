import { Department } from '@/interfaces/model/general/department';
import { Role } from '@/interfaces/api/general/user';
import { Locale } from '../api/general/language';

export interface User {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  phone: string;
  departments: Department[] | null;
  position: string;
  company_id: string;
  is_active: boolean;
  is_subscribe: boolean;
  role_id: number;
  role: Role;
  created_at: string | null;
  tfa_phone_number?: string | null;
  locale: Locale | null;
}
