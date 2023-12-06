import { UserResponse } from '@/interfaces/api/general/user';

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
  department: string;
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
  department: string;
  position: string;
  phone: string;
  email: string;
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

export interface CompanySubscriptionScheduleCreateRequestBody {
  plan_id: number;
  customer_id: string;
  company_id: string;
  coupon_code: string;
}

export interface CompanySubscriptionScheduleUpdateRequestBody {
  plan_id: number;
}

export interface CreateBillingPortalSessionRequestBody {
  url: string;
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

export interface CompanySdsIndexResponseUnitAssistantLog {
  id: number;
  sds_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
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

export interface CreateCompanySdsRequestUnit {
  sds_uuid: string;
  filename: string;
  replaced_name: string;
  upload_filename: string;
  timestamp: number;
  gcs_signed_url: string | null;
  note: string | null;
}

export interface CreateCompanySdsRequestBody {
  sdses: Array<CreateCompanySdsRequestUnit>;
}

export interface CompanySdsCountResponse {
  total: number;
}

export interface DeleteCompanySdsesRequestBody {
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
  updated_by: string;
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
    sds_section2_ghs: {
      id: number;
      sds_id: string;
      sds_product_id: number;
      explosives: string;
      flammable_gases: string;
      aerosols: string;
      oxidizing_gases: string;
      gases_under_pressure: string;
      flammable_liquids: string;
      flammable_solids: string;
      self_reactive: string;
      pyrophoric_liquids: string;
      pyrophoric_solids: string;
      self_heating: string;
      substances_and_mixtures: string;
      oxidizing_liquids: string;
      oxidizing_solids: string;
      organic_peroxides: string;
      corrosive_to_metals: string;
      desensitized_explosives: string;
      acute_toxicity_oral: string;
      acute_toxicity_dermal: string;
      acute_toxicity_inhalation_gases: string;
      acute_toxicity_inhalation_vapours: string;
      acute_toxicity_inhalation_dusts: string;
      acute_toxicity_inhalation_mists: string;
      skin_corrosion_irritation: string;
      serious_eye_damage_irritation: string;
      respiratory_sensitization: string;
      skin_sensitization: string;
      germ_cell_mutagenicity: string;
      carcinogenicity: string;
      aspiration_hazard: string;
      hazardous_to_the_aquatic_environment_acute: string;
      hazardous_to_the_aquatic_environment_long_term: string;
      hazardous_to_the_ozone_layer: string;
      deleted_at: string | null;
    };
    sds_section2_ghs_reproductive_toxicities: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      text: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_single_exposures: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      text: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_repeated_exposures: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      text: string;
      deleted_at: string | null;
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
        concentration_inequality_sign: number;
        concentration_min: number;
        concentration_max: number;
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
      flash_point_unit: string;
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
      boiling_point_unit: string;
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

export interface CompanySdsShowResponse {
  sds: {
    id: number;
    uuid: string;
    name: string;
    replaced_name: string;
    note: string;
    admin_note: string;
    status_id: number;
    timestamp: number;
    updated_by: string;
    company_id: string;
    published_at: string | null;
    revised_at: string | null;
    dynamic_list_result: Array<{
      id: number;
      name: string;
      company_id: string;
      sds_id: string;
      user_id: string | null;
      dynamic_list_id: number;
      source: string;
      cause: string | null;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    assistant_log_cross_checks: Array<CompanySdsIndexResponseUnitAssistantLog>;
    sds_section8_list: Array<{
      id: number;
      sds_id: string;
      skin_protection: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section14: {
      id: number;
      sds_id: string;
      un_number: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    };
    sds_products: Array<{
      id: number;
      name: string;
      sds_id: string;
      sds_section1_importers: Array<{
        id: number;
        name: string;
        address: string;
        phone: string;
        email: string;
        sds_id: string;
        sds_product_id: number;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section1_manufacturers: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        name: string;
        address: string;
        phone: string;
        email: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section2_ghs: {
        id: number;
        sds_id: string;
        sds_product_id: number;
        explosives: string;
        flammable_gases: string;
        aerosols: string;
        oxidizing_gases: string;
        gases_under_pressure: string;
        flammable_liquids: string;
        flammable_solids: string;
        self_reactive: string;
        pyrophoric_liquids: string;
        pyrophoric_solids: string;
        self_heating: string;
        substances_and_mixtures: string;
        oxidizing_liquids: string;
        oxidizing_solids: string;
        organic_peroxides: string;
        corrosive_to_metals: string;
        desensitized_explosives: string;
        acute_toxicity_oral: string;
        acute_toxicity_dermal: string;
        acute_toxicity_inhalation_gases: string;
        acute_toxicity_inhalation_vapours: string;
        acute_toxicity_inhalation_dusts: string;
        acute_toxicity_inhalation_mists: string;
        skin_corrosion_irritation: string;
        serious_eye_damage_irritation: string;
        respiratory_sensitization: string;
        skin_sensitization: string;
        germ_cell_mutagenicity: string;
        carcinogenicity: string;
        aspiration_hazard: string;
        hazardous_to_the_aquatic_environment_acute: string;
        hazardous_to_the_aquatic_environment_long_term: string;
        hazardous_to_the_ozone_layer: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      };
      sds_section2_label: {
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
      };
      sds_section2_ghs_reproductive_toxicities: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        text: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section2_ghs_toxicity_single_exposures: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        text: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section2_ghs_toxicity_repeated_exposures: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        text: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section3: {
        id: number;
        sds_id: string;
        sds_product_id: number;
        composition_id: number;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section3_id: number;
          material_name: string;
          concentration: string;
          encs_number: string;
          ishl_number: string;
          concentration_inequality_sign: number;
          concentration_min: number;
          concentration_max: number;
          concentration_unit: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section3_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      };
      sds_section9_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        condition: string;
        flash_point: string;
        physical_condition: string;
        form: string;
        measurement_method: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section9_flash_point_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        flash_point_min: number;
        flash_point_max: number;
        flash_point_inequality_sign: number;
        flash_point_unit: string;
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
        boiling_point_unit: string;
        boiling_point: string;
        measurement_method: string;
        note: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section8_acgih_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category_id: number;
        concentration: number;
        concentration_unit: string;
        concentration_note: string;
        amount: number;
        amount_unit: string;
        amount_note: string;
        other: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_acgih_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_acgih_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section8_jsoh_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category_concentration_id: number;
        category_dust_id: number;
        category_dust_respirable_id: number;
        concentration: number;
        concentration_unit: string;
        concentration_note: string;
        amount: number;
        amount_unit: string;
        amount_note: string;
        other: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_jsoh_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_jsoh_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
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
        concentration: number;
        concentration_unit: string;
        concentration_note: string;
        amount: number;
        amount_unit: string;
        amount_note: string;
        other: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_dnel_dmel_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_dnel_dmel_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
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
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section15_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section15_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    deleted_at: string | null;
    updated_at: string;
    sds_type: {
      id: number;
      sds_id: string;
      language_id: number;
      is_embedded: boolean;
      fee: number;
      comment: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    };
  };
}

export interface CompanySdsIndexResponse {
  sdses: Array<{
    id: number;
    uuid: string;
    name: string;
    replaced_name: string;
    note: string;
    admin_note: string;
    status_id: number;
    timestamp: number;
    created_by: string;
    created_user: UserResponse | null;
    updated_by: string;
    company_id: string;
    published_at: string | null;
    revised_at: string | null;
    dynamic_list_result: Array<{
      id: number;
      name: string;
      company_id: string;
      sds_id: string;
      user_id: string | null;
      dynamic_list_id: number;
      source: string;
      cause: string | null;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section8_list: Array<{
      id: number;
      sds_id: string;
      skin_protection: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section14: {
      id: number;
      sds_id: string;
      un_number: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    };
    sds_products: Array<{
      id: number;
      name: string;
      sds_id: string;
      sds_section1_importers: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        name: string;
        address: string;
        phone: string;
        email: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section1_manufacturers: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        name: string;
        address: string;
        phone: string;
        email: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section2_ghs: {
        id: number;
        sds_id: string;
        sds_product_id: number;
        explosives: string;
        flammable_gases: string;
        aerosols: string;
        oxidizing_gases: string;
        gases_under_pressure: string;
        flammable_liquids: string;
        flammable_solids: string;
        self_reactive: string;
        pyrophoric_liquids: string;
        pyrophoric_solids: string;
        self_heating: string;
        substances_and_mixtures: string;
        oxidizing_liquids: string;
        oxidizing_solids: string;
        organic_peroxides: string;
        corrosive_to_metals: string;
        desensitized_explosives: string;
        acute_toxicity_oral: string;
        acute_toxicity_dermal: string;
        acute_toxicity_inhalation_gases: string;
        acute_toxicity_inhalation_vapours: string;
        acute_toxicity_inhalation_dusts: string;
        acute_toxicity_inhalation_mists: string;
        skin_corrosion_irritation: string;
        serious_eye_damage_irritation: string;
        respiratory_sensitization: string;
        skin_sensitization: string;
        germ_cell_mutagenicity: string;
        carcinogenicity: string;
        aspiration_hazard: string;
        hazardous_to_the_aquatic_environment_acute: string;
        hazardous_to_the_aquatic_environment_long_term: string;
        hazardous_to_the_ozone_layer: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      };
      sds_section2_label: {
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
      };
      sds_section2_ghs_reproductive_toxicities: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        text: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section2_ghs_toxicity_single_exposures: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        text: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section2_ghs_toxicity_repeated_exposures: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        text: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section3: {
        id: number;
        sds_id: string;
        sds_product_id: number;
        composition_id: number;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section3_id: number;
          material_name: string;
          concentration: string;
          encs_number: string;
          ishl_number: string;
          concentration_inequality_sign: number;
          concentration_min: number;
          concentration_max: number;
          concentration_unit: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section3_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      };
      sds_section9_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        condition: string;
        flash_point: string;
        physical_condition: string;
        form: string;
        measurement_method: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section9_flash_point_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        flash_point_min: number;
        flash_point_max: number;
        flash_point_inequality_sign: number;
        flash_point_unit: string;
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
        boiling_point_unit: string;
        boiling_point: string;
        measurement_method: string;
        note: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section8_acgih_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category_id: number;
        concentration: number;
        concentration_unit: string;
        concentration_note: string;
        amount: number;
        amount_unit: string;
        amount_note: string;
        other: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_acgih_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_acgih_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section8_jsoh_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category_concentration_id: number;
        category_dust_id: number;
        category_dust_respirable_id: number;
        concentration: number;
        concentration_unit: string;
        concentration_note: string;
        amount: number;
        amount_unit: string;
        amount_note: string;
        other: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_jsoh_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_jsoh_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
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
        concentration: number;
        concentration_unit: string;
        concentration_note: string;
        amount: number;
        amount_unit: string;
        amount_note: string;
        other: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_dnel_dmel_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_dnel_dmel_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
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
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section15_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section15_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    deleted_at: string | null;
    updated_at: string;
    sds_type: {
      id: number;
      sds_id: string;
      language_id: number;
      is_embedded: boolean;
      fee: number;
      comment: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    };
    assistant_log_cross_checks: Array<CompanySdsIndexResponseUnitAssistantLog>;
  }>;
}
