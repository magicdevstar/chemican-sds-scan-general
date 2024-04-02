import { TagResponse } from '@/interfaces/model/general/tag';

export interface SdsTagUpdateBody {
  tags: Array<TagResponse>
}

export interface SdsTagUpdateRequest {
  companyId: string;
  sdsId: string;
  tags: Array<TagResponse>;
}