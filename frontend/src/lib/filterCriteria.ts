import { Department } from '@/interfaces/model/general/department';
import { TagResponse } from '@/interfaces/model/general/tag';

export interface FilterCriteria {
  statusGroupId: string[];
  uploadUsers: string[];
  tags: TagResponse[];
  departments: Department[];
  sdsName: string;
  productName: string;
  revisedAtStartDate: string;
  revisedAtEndDate: string;
  createdAtStartDate: string;
  createdAtEndDate: string;
}

export interface DynamicListResultFilterCriteria {
  statusGroupId: string[];
  uploadUsers: string[];
  tags: TagResponse[];
  departments: Department[];
  pdfName?: string;
  productName?: string;
  note?: string;
  cause?: string;
  revisedAtStartDate?: string;
  revisedAtEndDate?: string;
  createdAtStartDate?: string;
  createdAtEndDate?: string;
  updatedAtStartDate?: string;
  updatedAtEndDate?: string;
  isNew?: boolean;
}
