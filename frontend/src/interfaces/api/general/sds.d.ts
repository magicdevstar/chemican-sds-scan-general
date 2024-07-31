import { Department } from '@/interfaces/model/general/department';
import {
  Sds,
  SdsDynamicListResult,
  SdsProduct,
  SdsSection14,
  SdsSection8,
} from '@/interfaces/model/general/sds';
import { SdsType } from '@/interfaces/model/general/sds_type';
import { TagResponse } from '@/interfaces/model/general/tag';
import { CompanySdsIndexResponseUnitAssistantLog } from './company';
import { AssistantLogCannotAnalysis } from '@/interfaces/model/general/assistant_log_cannot_analysis';
import { AssistantLogReconfirmation } from '@/interfaces/model/general/assistant_log_reconfirmation';
import { UserShowResponse } from './user';

export interface SdsResponse extends Sds {
  departments: Array<Department>;
  tags: Array<TagResponse>;
  created_user: UserShowResponse | null;
  dynamic_list_result: Array<SdsDynamicListResult>;
  sds_section8_list: Array<SdsSection8>;
  sds_section14: SdsSection14;
  sds_products: Array<SdsProduct>;
  sds_type: SdsType;
  assistant_log_cross_checks: Array<CompanySdsIndexResponseUnitAssistantLog>;
  assistant_log_cannot_analysis?: Array<AssistantLogCannotAnalysis>;
  assistant_log_reconfirmation?: Array<AssistantLogReconfirmation>;
}

// SDS一覧のデータ型
export interface CompanySds extends SdsResponse {
  check: boolean;
}

// 要確認SDSのデータ型
export interface ReconfirmationSds extends SdsResponse {
  check: boolean;
  comment: string;
  comment_created_at: string;
}

export interface SdsTagUpdateBody {
  tags: Array<TagResponse>;
}

export interface SdsTagUpdateRequest {
  companyId: string;
  sdsId: string;
  tags: Array<TagResponse>;
}
