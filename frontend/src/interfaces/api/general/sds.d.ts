import { TagResponse } from '@/interfaces/model/general/tag';

export interface DemoRequestBody {
  file: File;
}

export interface DemoResponseBody {
  data: Array<DemoResponseBodyUnit>;
}

export interface DemoResponseBodyUnit {
  bbox?: Array<number>;
  char_range?: Array<number>;
  label?: string;
  text?: string;
  section?: number;
}

export interface SdsTagUpdateBody {
  tags: Array<TagResponse>
}

export interface SdsTagUpdateRequest {
  companyId: string;
  sdsId: string;
  tags: Array<TagResponse>;
}