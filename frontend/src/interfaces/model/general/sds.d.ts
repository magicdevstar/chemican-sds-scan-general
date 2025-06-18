import { Department } from '@/interfaces/model/general/department';
import { Attachment } from '@/interfaces/model/general/attachment';
import { User } from '@/interfaces/vuex/user';
import { TagResponse } from './tag';
import { ProductCode } from './product_code';

// TODO: このSdsは今の役割をSdsResponseに委譲し、基本的な定義に縮退したい
export interface Sds {
  id: number;
  uuid: string;
  replaced_name: string;
  name: string;
  product_codes: Array<ProductCode>;
  note: string;
  admin_note: string;
  status_id: number;
  timestamp: number;
  departments: Department[];
  assignee_users: User[];
  created_by: string;
  created_user: User | null;
  updated_by: string;
  company_id: string;
  published_at: string | null;
  revised_at: string | null;
  revision_status?: string | null;
  supplier_confirmed_at: string | null;
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
  assessed_at: string | null;
  dynamic_list_result: Array<SdsDynamicListResult>;
  sds_section8_list: Array<SdsSection8>;
  sds_section14: SdsSection14;
  sds_products: Array<SdsProduct>;
  assistant_log_cross_checks: Array<AssistantLogCrossCheck>;
  tags: Array<TagResponse>;
  attachments: Array<Attachment>;
  same_name_sds_info?: Array<{
    name: string;
    revised_at: string;
    uuid: string;
  }>;
  edit_histories: Array<SdsEditHistoryResponse>;
}

export interface SdsProduct {
  id: number;
  name: string;
  sds_id: string;
  sds_section1_manufacturers: Array<SdsSection1Manufacturer>;
  sds_section1_importers: Array<SdsSection1Manufacturer>;
  sds_section2_list: Array<SdsSection2>;
  sds_section2_label: SdsSection2Label;
  sds_section3: SdsSection3;
  sds_section8_acgih_list: Array<SdsSection8ACGIH>;
  sds_section8_jsoh_list: Array<SdsSection8JSOH>;
  sds_section8_dnel_dmel_list: Array<SdsSection8DNELDMEL>;
  sds_section9_list: Array<SdsSection9>;
  sds_section9_flash_point_list: Array<SdsSection9FlashPoint>;
  sds_section9_boiling_point_list: Array<SdsSection9BoilingPoint>;
  sds_section15_list: Array<SdsSection15>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection1Importer {
  id: number;
  sds_id: string;
  sds_product_id: number;
  name: string;
  address: string;
  department: string;
  phone: string;
  email: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection1Manufacturer {
  id: number;
  sds_id: string;
  sds_product_id: number;
  name: string;
  address: string;
  department: string;
  phone: string;
  email: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection2 {
  id: number;
  sds_id: string;
  sds_product_id: number;
  item_id: number;
  category_id: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  sds_section2_hazard_list: Array<SdsSection2Hazard>;
}

export interface SdsSection2Hazard {
  id: number;
  sds_id: string;
  sds_section2_id: number;
  hazard_id: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection2Label {
  id: number;
  sds_id: string;
  sds_product_id: number;
  bomb: boolean;
  fire: boolean;
  fire_circle: boolean;
  gas: boolean;
  toxic: boolean;
  corrosion: boolean;
  exclamation: boolean;
  health: boolean;
  environment: boolean;
  signal_words: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection3ImpurityMaterial {
  id: number;
  sds_id: string;
  sds_section3_id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  concentration_inequality_sign: number;
  concentration_min: number | null;
  concentration_max: number | null;
  concentration_unit: string;
  is_stated: boolean;
  cas_list: Array<SdsSection3ImpurityCas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection3ImpurityCas {
  id: number;
  sds_id: string;
  sds_section3_impurity_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection3 {
  id: number;
  sds_id: string;
  sds_product_id: number;
  composition_id: number;
  synonyms: string[];
  aliases: string[];
  chemical_properties: string[];
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  material_list: Array<SdsSection3Material>;
  impurity_list: Array<SdsSection3ImpurityMaterial>;
}

export interface SdsSection3Material {
  id: number;
  sds_id: string;
  sds_section3_id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  concentration_inequality_sign: number;
  concentration_min: number | null;
  concentration_max: number | null;
  concentration_unit: string;
  is_stated: boolean;
  cas_list: Array<SdsSection3Cas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection3Cas {
  id: number;
  sds_id: string;
  sds_section3_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8 {
  id: number;
  sds_id: string;
  skin_protection: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8ACGIH {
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
  material_list: Array<SdsSection8ACGIHMaterial>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8ACGIHMaterial {
  id: number;
  sds_id: string;
  sds_section8_acgih_id: number;
  material_name: string;
  cas_list: Array<SdsSection8ACGIHCas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8ACGIHCas {
  id: number;
  sds_id: string;
  sds_section8_acgih_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8JSOH {
  id: number;
  sds_id: string;
  sds_product_id: number;
  category_dust_id: number;
  category_dust_respirable_id: number;
  category_concentration_id: number;
  concentration: number | null;
  concentration_unit: string;
  concentration_note: string;
  amount: number | null;
  amount_unit: string;
  amount_note: string;
  other: string;
  material_list: Array<SdsSection8JSOHMaterial>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8JSOHMaterial {
  id: number;
  sds_id: string;
  sds_section8_jsoh_id: number;
  material_name: string;
  cas_list: Array<SdsSection8JSOHCas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8JSOHCas {
  id: number;
  sds_id: string;
  sds_section8_jsoh_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8DNELDMEL {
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
  material_list: Array<SdsSection8DNELDMELMaterial>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8DNELDMELMaterial {
  id: number;
  sds_id: string;
  sds_section8_dnel_dmel_id: number;
  material_name: string;
  cas_list: Array<SdsSection8DNELDMELCas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8DNELDMELCas {
  id: number;
  sds_id: string;
  sds_section8_dnel_dmel_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection9 {
  id: number;
  sds_id: string;
  sds_product_id: number;
  condition: string;
  form: string;
  physical_condition: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection9FlashPoint {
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
}

export interface SdsSection9BoilingPoint {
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
}

export interface SdsSection14 {
  id: number;
  sds_id: string;
  un_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection15 {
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
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  material_list: Array<SdsSection15Material>;
}

export interface SdsSection15Material {
  id: number;
  sds_id: string;
  sds_section15_id: number;
  material_name: string;
  cas_list: Array<SdsSection15Cas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection15Cas {
  id: number;
  sds_id: string;
  sds_section15_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsDynamicListResult {
  id: number;
  name: string;
  company_id: string;
  sds_id: string;
  user_id: string | null;
  dynamic_list_id: number;
  source: number;
  cause: string | null;
  note: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export type AssistantLogCrossCheck = {
  id: number;
  sds_id: string;
  started_at: string | null;
  ended_at: string | null;
  deleted_at: string | null;
};

export interface SdsEditHistoryResponse {
  uuid: string;
  sds_id: string;
  user_id: string;
  edited_at: string;
  details: Array<{
    uuid: string;
    sds_product_id: number | null;
    section: number;
    edit_entity: string;
    action: string;
    raw_column_name: string;
    column_name: string;
    column_type: string;
    before_value: string;
    after_value: string;
    value_prefix: string;
  }>;
  created_at: string;
  updated_at: string;
}

export interface SdsEditHistory {
  uuid: string;
  sds_id: string;
  user: {
    uuid: string;
    first_name: string;
    last_name: string;
    middle_name: string;
  };
  edited_at: string;
  details: Array<SdsEditHistoryDetail>;
  created_at: string;
  updated_at: string;
}

export interface SdsEditHistoryDetail {
  uuid: string;
  sds_product: {
    id: number;
    name: string;
  } | null;
  section: number;
  edit_entity: string;
  action: string;
  raw_column_name: string;
  column_name: string;
  column_type: string;
  before_value: string;
  after_value: string;
  value_prefix: string;
}
