import { AssistantLogCrossCheck } from '@/interfaces/model/general/assistant_log_cross_check';
import { TagResponse } from '@/interfaces/model/general/tag';
import { Attachment } from '@/interfaces/model/general/attachment';
import { ProductCode } from '@/interfaces/model/general/product_code';
import { ActiveFeature } from '@/interfaces/vuex/company';
import { SdsResponse } from './sds';
import { SortState } from '@/composables/useSds';
import { SdsesFilterParams } from '@/composables/useSdsFilter';
import { SdsEditHistoryResponse } from '@/interfaces/model/general/sds';

export interface CompanyShowResponse {
  uuid: string;
  name: string;
  phone: string;
  customer_id: string;
  active_features: ActiveFeature[];
  subscription_id: string;
  plan_id: number;
  sds_expiration_years: number;
  attachment_limit_id: number;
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
  sds_expiration_years: number;
  next_paid_at: Date | null;
  renewed_at: Date | null;
  subscribed_at: Date | null;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface CompanySettingsUpdateRequestBody {
  sds_expiration_years: number;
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
  is_subscribe: boolean;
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

export type UpdateMe2FaRequestBody = {
  tfa_phone_number?: string;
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

export type CompanyWhiteListIpGetResponse = {
  data: {
    id: string;
    company_id: string;
    name: string;
    ip_address: string;
    created_at: string;
    updated_at: string;
  }[];
};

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
  hash_value: string | null;
}

export interface CreateAttachmentRequestUnit {
  uuid: string;
  sds_id: string;
  name: string;
  mime_type: string;
  gcs_signed_url: string;
}

export interface CreateCompanySdsRequestBody {
  sds_list: CreateCompanySdsRequestUnit[];
  department_id_list: string[];
}

export interface CompanySdsCountResponse {
  total: number;
}

export interface DeleteCompanySdsesRequestBody {
  filters: SdsFilters;
  sds_uuid_list: Array<string>;
}

export interface UpdateCompanySdsSdsRequestBody {
  uuid: string;
  company_id: string;
  company_name: string;
  product_name: string;
  sds_id: string;
}

interface ExportOperation {
  name: string;
  formats?: string[];
  selectable_character_code: boolean;
}

interface GetCompanyExportOperationsResponse {
  normal: ExportOperation[];
  custom?: ExportOperation[];
}

export interface DownloadCompanySdsesCSVRequestQuery {
  filters: SdsFilters;
  sds_uuid_list: Array<string>;
}

export interface DownloadCompanySdsesPDFRequestQuery {
  filters: SdsFilters;
  sds_uuid_list: Array<string>;
}

export interface UploadCompanySdsesCSVRequestBody {
  filters: SdsFilters;
  sds_uuid_list: Array<string>;
  sds_data: string;
  isApproved: boolean;
}

export interface UploadCompanySdsesCSVPreviewResponse {
  total_number: number;
  name_changed_number: number;
  risk_assess_date_changed_number: number;
  supplier_confirmation_date_changed_number: number;
  department_changed_number: number;
  tag_changed_number: number;
  product_code_changed_number: number;
  status_code: number;
  error: {
    msg: string;
  };
}

export type UploadCompanySdsesCSVResponse =
  | 'success'
  | UploadCompanySdsesCSVPreviewResponse;

export interface UpdateCompanySdsRequestBody {
  name: string;
  note: string;
  attachments: Attachment[];
  product_codes: ProductCode[];
  status_id: number;
  published_at: string | null;
  revised_at: string | null;
  supplier_confirmed_at: string | null;
  assessed_at: string | null;
  updated_by: string;
  department_id_list: string[];
  tag_id_list: string[];
  assignee_user_id_list: string[];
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
      department: string;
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
      department: string;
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
      synonyms: string[];
      aliases: string[];
      chemical_properties: string[];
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
      physical_condition: string;
      form: string;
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
      measurement_method: string;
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
      measurement_method: string;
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
  assignee_user_id_list: string[];
  note: string;
  supplier_confirmed_at: string | null;
  assessed_at: string | null;
  attachments: Attachment[];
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
  name: string;
  color: number;
}

export interface CompanyTagCreateResponse {
  name: string;
  company_id: string;
  created_at: Date | null;
  updated_at: Date | null;
}

export interface UpdateCompanySdsesRequestBody {
  filters: SdsFilters;
  sds_uuid_list: string[];
  add_department_id_list?: string[];
  add_tag_id_list?: number[];
  delete_department_id_list?: string[];
  delete_tag_id_list?: number[];
}

type SdsAttributeIncludes = Partial<
  Record<
    | 'has_product'
    | 'has_section1'
    | 'has_section2'
    | 'has_section3'
    | 'has_section8'
    | 'has_section8_acgih'
    | 'has_section8_jsoh'
    | 'has_section8_dnel_dmel'
    | 'has_section9'
    | 'has_section14'
    | 'has_section15'
    | 'has_assistant_log_cannot_analysis'
    | 'has_assistant_log_reconfirmation',
    boolean
  >
>;

export interface SdsFilters {
  created_at_end_date?: string;
  created_at_start_date?: string;
  department_id_list?: Array<string>;
  is_latest_only?: boolean;
  keyword_list?: Array<string>;
  product_name?: string;
  manufacturer_name?: string;
  product_code?: string;
  revised_at_end_date?: string;
  revised_at_start_date?: string;
  sds_name?: string;
  status_id_list?: Array<number>;
  tag_id_list?: Array<number>;
  user_id_list?: Array<string>;
  dynamic_list_id_list?: Array<number>;
}

// TODO: SdsFilters can't be "filters" object in fastapi get query
// requires fastapi version 0.115.0
// https://fastapi.tiangolo.com/tutorial/query-param-models/
export interface GetCompanySdsesRequestQuery
  extends SdsFilters,
    SdsAttributeIncludes {
  page: number;
  limit: number;
  sortState: SortState | null;
}

export interface ExportCompanySdsesRequest extends SdsFilters {
  is_whole_sdses?: boolean;
  is_selected_whole_sdses?: boolean;
  export_type: 'normal' | 'custom';
  file_format: string;
  export_format: string | undefined;
  character_code: 'utf-8' | 'shift-jis' | undefined;
  sds_uuid_list?: Array<string>;
}
export interface GetCompanySdsesCountRequestQuery extends SdsFilters {}

export interface SdsFiltersAndIncludes
  extends SdsFilters,
    SdsAttributeIncludes {}

// PeriodicExport
export interface GetSendableCompanyUser {
  user_id: string;
  user_name: string;
  disabled: boolean;
}
export interface GetCompanyPeriodicExportSetting {
  id: number;
  name: string;
  description: string | undefined;
  export_type: string;
  export_file_format: string;
  export_format: string | undefined;
  export_character_code: string | undefined;
  export_time: string;
  export_frequency: string;
  export_date_pattern: string | undefined;
  export_day_of_week: string | undefined;
  last_execute_at: string | null;
  next_execute_at: string | null;
  created_by: string;
  created_user_id: string;
  created_at: string;
  enabled: boolean;
}
export interface GetCompanyPeriodicExportSettingDetail {
  id: number;
  name: string;
  description: string | undefined;
  export_type: string;
  export_file_format: string;
  export_format: string | undefined;
  export_character_code: string | undefined;
  export_time: string;
  export_frequency: string;
  export_date_pattern: string | undefined;
  export_day_of_week: string | undefined;
  created_by: string;
  cc_user_ids: string[] | undefined;
}
export interface GetCompanyPeriodicExportSettingsResponse {
  exportSettings: GetCompanyPeriodicExportSetting[];
}
export interface CreateCompanyPeriodicExportSettingRequest {
  name: string;
  description: string | undefined;
  export_type: string;
  export_file_format: string;
  export_format: string | undefined;
  export_character_code: string | undefined;
  export_time: string;
  export_frequency: string;
  export_date_pattern: string | undefined;
  export_day_of_week: string | undefined;
  cc_user_ids: string[] | undefined;
}
export interface UpdateCompanyPeriodicExportSettingRequest {
  name: string;
  description: string | undefined;
  export_type: string;
  export_file_format: string;
  export_format: string | undefined;
  export_character_code: string | undefined;
  export_time: string;
  export_frequency: string;
  export_date_pattern: string | undefined;
  export_day_of_week: string | undefined;
  cc_user_ids: string[] | undefined;
}

type UserSearchCriteria = {
  uuid: string;
  name: string;
  criteria: SdsesFilterParams;
};

export type GetUserSearchCriteriaResponse = UserSearchCriteria[];
export type PostUserSearchCriteriaResponse = UserSearchCriteria;
export type PutUserSearchCriteriaResponse = UserSearchCriteria;

export type GetEditHistoriesResponse = SdsEditHistoryResponse;
