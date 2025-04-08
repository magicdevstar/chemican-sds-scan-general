import { Department } from '@/interfaces/model/general/department';
import { TagResponse } from '@/interfaces/model/general/tag';

export interface DynamicListResultFilterCriteria {
  assigneeUsers: string[];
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
  // add the status of isNewSds and isNewChecklist
  isNewChecklist?: boolean;
  isNewSds?: boolean;
}
