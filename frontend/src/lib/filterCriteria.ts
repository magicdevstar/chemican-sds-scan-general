import { Department } from '@/interfaces/model/general/department';
import { TagResponse } from '@/interfaces/model/general/tag';

export interface FilterCriteria {
  statusGroupId: string[];
  uploadUsers: string[];
  tags: TagResponse[];
  departments: Department[];
}
