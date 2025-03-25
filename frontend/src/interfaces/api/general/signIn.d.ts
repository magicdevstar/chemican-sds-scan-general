export interface SignUpRequestBody {
  email: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  password: string;
  company_name: string;
  department: string;
  position: string;
  phone: string;
  locale: string;
}

export interface SignUpResponse {
  email: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  password: string;
  company_name: string;
  department: string;
  position: string;
  phone: string;
}
