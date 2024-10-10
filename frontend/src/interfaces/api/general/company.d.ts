import { AssistantLogCrossCheck } from '@/interfaces/model/general/assistant_log_cross_check';
import { TagResponse } from '@/interfaces/model/general/tag';
import { SdsResponse } from './sds';
import { SortState } from '@/composables/useSds';

export interface CompanyShowResponse {
  uuid: string;
  name: string;
  phone: string;
  customer_id: string;
  subscription_id: string;
  plan_id: number;
  next_paid_at: Date | null;
  renewed_at: Date | null;
  subscribed_at: Date | null;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface CompanyUserResponseUnit {
  email: string;
  is_active: boolean;
  role_id: number;
  first_name: string;
  last_name: string;
  middle_name: string;
  phone: string;
  position: string;
  company_id: string;
  id: number;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface CompanyUpdateRequestParams {
  companyId: string;
}

export interface CompanyUpdateRequestBody {
  name: string;
  phone: string;
}

export interface CompanyUpdateResponse {
  uuid: string;
  name: string;
  phone: string;
  customer_id: string;
  subscription_id: string;
  plan_id: number;
  next_paid_at: Date | null;
  renewed_at: Date | null;
  subscribed_at: Date | null;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface CompanyDeleteResponse {
  uuid: string;
  name: string;
  phone: string;
  customer_id: string;
  subscription_id: string;
  plan_id: number;
  next_paid_at: Date | null;
  renewed_at: Date | null;
  subscribed_at: Date | null;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface CompanyUserCreateRequestBody {
  first_name: string;
  last_name: string;
  middle_name: string;
  departments: string[];
  position: string;
  phone: string;
  email: string;
  role_id: number;
}

export interface CompanyUserCreateResponse {
  id: number;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export type UpdateCompanyUserRequestBody = {
  first_name: string;
  last_name: string;
  middle_name: string;
  position: string;
  phone: string;
  is_subscribe: boolean;
  role_id: number;
  department_id_list: string[];
};

export interface CompanyDepartmentCreateRequestBody {
  name: string;
}
export interface CompanyDepartmentUpdateRequestBody {
  name: string;
}

export interface CompanyDepartmentCreateResponse {
  uuid: string;
  name: string;
}

export interface CompanyDepartmentUpdateResponse {
  uuid: string;
  name: string;
}

export interface CompanyWhitelistIpCreateRequestBody {
  ip_address: string;
  name: string;
}

export interface CompanyWhitelistIpCreateResponse {
  id: number;
  ip_address: string;
  name: string;
  company_id: string;
  created_at: Date | null;
  updated_at: Date | null;
}

export interface ISessionCreate {
  customer_id: string;
  price_id: string;
}
export interface CompanySdsSingleResponse {
  file: CompanySdsIndexResponseUnit;
}

export interface CompanySdsIndexResponseUnit {
  id: number;
  uuid: string;
  name: string;
  replaced_name: string;
  note: string;
  admin_note: string;
  company_id: string;
  status_id: number;
  sds_products: Array<CompanySdsIndexResponseUnitSdsProduct>;
  timestamp: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  published_at: string;
  revised_at: string;
}

export interface CompanySdsIndexResponseUnitSds {
  uuid: string;
  assistant_logs: Array<CompanySdsIndexResponseUnitAssistantLog>;
  sds_id: string;
  company_id: string;
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
}

export interface CompanySdsIndexResponseUnitAssistantLog
  extends AssistantLogCrossCheck {
  user: CompanySdsIndexResponseUnitAssistantLogUser;
}

export interface CompanySdsIndexResponseUnitSdsProduct {
  id: number;
  name: string;
  sds_id: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsIndexResponseUnitAssistantLogUser {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
}

export interface CompanySdsDataResponse {
  data: string;
}

export interface TagBody {
  id: number;
  name: string;
}

export interface CreateCompanySdsRequestUnit {
  sds_uuid: string;
  filename: string;
  replaced_name: string;
  upload_filename: string;
  timestamp: number;
  gcs_signed_url: string | null;
  note: string | null;
  tags: TagResponse[];
}

export interface CreateCompanySdsRequestBody {
  sds_list: CreateCompanySdsRequestUnit[];
  department_id_list: string[];
}

export interface CompanySdsCountResponse {
  total: number;
}

export interface DeleteCompanySdsesRequestBody extends CompanySdsesFilter {
  sds_uuid_list: Array<string>;
}

export interface UpdateCompanySdsSdsRequestBody {
  uuid: string;
  company_id: string;
  company_name: string;
  product_name: string;
  sds_id: string;
}

export interface UpdateCompanySdsRequestBody {
  name: string;
  note: string;
  status_id: number;
  published_at: string | null;
  revised_at: string | null;
  supplier_confirmed_at: string | null;
  assessed_at: string | null;
  updated_by: string;
  department_id_list: string[];
  tag_id_list: string[];
  deleted_at: string | null;
  sds_section8_list: Array<{
    id: number;
    sds_id: string;
    skin_protection: string;
    deleted_at: string | null;
  }>;
  sds_section14: {
    id: number;
    sds_id: string;
    un_number: string;
    deleted_at: string | null;
  };
  products: Array<{
    id: number;
    sds_id: string;
    name: string;
    deleted_at: string | null;
    sds_section1_importers: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      name: string;
      phone: string;
      address: string;
      email: string;
      deleted_at: string | null;
    }>;
    sds_section1_manufacturers: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      name: string;
      phone: string;
      address: string;
      email: string;
      deleted_at: string | null;
    }>;
    sds_section2_label: {
      id: number;
      sds_id: string;
      sds_product_id: number;
      bomb: boolean;
      fire: boolean;
      fire_circle: boolean;
      gas: boolean;
      corrosion: boolean;
      toxic: boolean;
      exclamation: boolean;
      health: boolean;
      environment: boolean;
      signal_words: string;
      deleted_at: string | null;
    };
    sds_section2_list: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      item_id: number;
      category_id: number;
      deleted_at: string | null;
      sds_section2_hazard_list: Array<{
        id: number;
        sds_id: string;
        sds_section2_id: number;
        hazard_id: number;
        deleted_at: string | null;
      }>;
    }>;
    sds_section3: {
      id: number;
      sds_id: string;
      sds_product_id: number;
      composition_id: number;
      deleted_at: string | null;
      material_list: Array<{
        id: number;
        sds_id: string;
        sds_section3_id: number;
        material_name: string;
        concentration: string;
        encs_number: string;
        ishl_number: string;
        is_stated: boolean;
        concentration_inequality_sign: number;
        concentration_min: number | null;
        concentration_max: number | null;
        concentration_unit: string;
        cas_list: Array<{
          id: number;
          sds_id: string;
          sds_section3_material_id: number;
          cas_number: string;
          deleted_at: string | null;
        }>;
        deleted_at: string | null;
      }>;
    };
    sds_section8_acgih_list: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      category_id: number;
      concentration: number | null;
      concentration_unit: string;
      concentration_note: string;
      amount: number | null;
      amount_unit: string;
      amount_note: string;
      other: string;
      deleted_at: string | null;
      material_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_acgih_id: number;
        material_name: string;
        deleted_at: string | null;
        cas_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_acgih_material_id: number;
          cas_number: string;
          deleted_at: string | null;
        }>;
      }>;
    }>;
    sds_section8_jsoh_list: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      category_concentration_id: number;
      category_dust_id: number;
      category_dust_respirable_id: number;
      concentration: number | null;
      concentration_unit: string;
      concentration_note: string;
      amount: number | null;
      amount_unit: string;
      amount_note: string;
      other: string;
      deleted_at: string | null;
      material_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_jsoh_id: number;
        material_name: string;
        deleted_at: string | null;
        cas_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_jsoh_material_id: number;
          cas_number: string;
          deleted_at: string | null;
        }>;
      }>;
    }>;
    sds_section8_dnel_dmel_list: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      category_user_id: number;
      category_term_id: number;
      category_dust_route_id: number;
      category_measurement_id: number;
      concentration: number | null;
      concentration_unit: string;
      concentration_note: string;
      amount: number | null;
      amount_unit: string;
      amount_note: string;
      other: string;
      deleted_at: string | null;
      material_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_dnel_dmel_id: number;
        material_name: string;
        deleted_at: string | null;
        cas_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_dnel_dmel_material_id: number;
          cas_number: string;
          deleted_at: string | null;
        }>;
      }>;
    }>;
    sds_section9_list: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      condition: string;
      flash_point: string;
      physical_condition: string;
      form: string;
      measurement_method: string;
      deleted_at: string | null;
    }>;
    sds_section9_flash_point_list: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      flash_point_min: number;
      flash_point_max: number;
      flash_point_inequality_sign: number;
      unit_id: number;
      flash_point: string;
      measurement_method: string;
      note: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section9_boiling_point_list: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      boiling_point_min: number;
      boiling_point_max: number;
      boiling_point_inequality_sign: number;
      unit_id: number;
      boiling_point: string;
      measurement_method: string;
      note: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section15_list: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      law_id: number;
      regulation1_id: number;
      regulation2_id: number;
      regulation3_id: number;
      regulation4_id: number;
      regulation5_id: number;
      applicable: boolean;
      text: string;
      deleted_at: string | null;
      material_list: Array<{
        id: number;
        sds_id: string;
        sds_section15_id: number;
        material_name: string;
        deleted_at: string | null;
        cas_list: Array<{
          id: number;
          sds_id: string;
          sds_section15_material_id: number;
          cas_number: string;
          deleted_at: string | null;
        }>;
      }>;
    }>;
  }>;
}

export interface UpdateReconfirmationSdsRequestBody {
  department_id_list: string[];
  tag_id_list: number[];
  note: string;
  supplier_confirmed_at: string | null;
  assessed_at: string | null;
}

export interface CompanySdsShowResponse {
  sds: SdsResponse;
}

export interface CompanySdsIndexResponse {
  sdses: Array<SdsResponse>;
}

export interface CompanyTagCreateRequestBody {
  name: string;
  color: number;
}

export interface CompanyTagUpdateRequestBody {
  id: number;
  name: string;
  color: number;
}

export interface CompanyTagCreateResponse {
  name: string;
  company_id: string;
  created_at: Date | null;
  updated_at: Date | null;
}

export interface UpdateCompanySdsesRequestBody extends CompanySdsesFilter {
  sds_uuid_list: string[];
  add_department_id_list?: string[];
  add_tag_id_list?: number[];
  delete_department_id_list?: string[];
  delete_tag_id_list?: number[];
}

export interface CompanySdsesFilter {
  is_selected_whole_sdses?: boolean;
  status_id_list: Array<number>;
  user_id_list: Array<string>;
  tag_id_list: Array<number>;
  department_id_list: Array<string>;
  keyword_list: Array<string>;
  sds_name: string;
  product_name: string;
  revised_at_start_date: string;
  revised_at_end_date: string;
  created_at_start_date: string;
  created_at_end_date: string;
  has_product: boolean;
  has_section1: boolean;
  has_section2: boolean;
  has_section3: boolean;
  has_section8: boolean;
  has_section8_acgih: boolean;
  has_section8_jsoh: boolean;
  has_section8_dnel_dmel: boolean;
  has_section9: boolean;
  has_section14: boolean;
  has_section15: boolean;
  has_assistant_log_cannot_analysis: boolean;
  has_assistant_log_reconfirmation: boolean;
  is_latest_only: boolean;
}

type SdsAttributeIncludes = Array<
  'product' |
  'section1' |
  'section2' |
  'section3' |
  'section8' |
  'section8_acgih' |
  'section8_jsoh' |
  'section8_dnel_dmel' |
  'section9' |
  'section14' |
  'section15' |
  'assistant_log_cannot_analysis' |
  'assistant_log_reconfirmation'
>;

export interface SdsFilters {
  created_at_end_date?: string;
  created_at_start_date?: string;
  department_id_list?: Array<string>;
  is_latest_only?: boolean;
  keyword_list?: Array<string>;
  product_name?: string;
  revised_at_end_date?: string;
  revised_at_start_date?: string;
  sds_name?: string;
  status_id_list?: Array<number>;
  tag_id_list?: Array<number>;
  user_id_list?: Array<string>;
}

// TODO: SdsFilters can't be "filters" object in fastapi get query
// requires fastapi version 0.115.0
// https://fastapi.tiangolo.com/tutorial/query-param-models/
export interface GetCompanySdsesRequestQuery extends SdsFilters {
  is_selected_whole_sdses?: boolean;
  includes?: SdsAttributeIncludes
  page: number;
  limit: number;
  sortState: SortState | null;
}
export interface GetCompanySdsesAsExcelRequestQuery extends SdsFilters {
  is_selected_whole_sdses?: boolean;
  includes?: SdsAttributeIncludes;
  export_type: 'normal' | 'csv' | 'simple';
  export_format: 'sds' | 'product' | 'chemical' | undefined;
  character_code: 'utf-8' | 'shift-jis';
  status_id_list: Array<number>;
  sds_uuid_list?: Array<string>;
}
export interface GetCompanySdsesCountRequestQuery extends SdsFilters {
  is_selected_whole_sdses?: boolean;
}
