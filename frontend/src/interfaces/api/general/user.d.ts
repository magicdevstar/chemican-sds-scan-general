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
  role_id: number;
  created_at: string | null;
  updated_at: string | null;
  deleted_at: string | null;
  hashed_password: string;
};

export type UserShowResponse = Omit<UserResponse, 'hashed_password'>;

export interface UserUpdateRequestBody {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  phone: string;
  department: string;
  position: string;
  company_id: string;
  is_active: boolean;
  created_at: string | null;
  updated_at: string | null;
  deleted_at: string | null;
}

export type UserUpdateResponse = Omit<UserResponse, 'hashed_password'>;
