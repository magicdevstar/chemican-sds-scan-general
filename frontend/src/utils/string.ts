import { Department } from '@/interfaces/model/general/department';

export const getJoinedDepartmentName = (departments?: Department[]): string => {
  if (!departments) return '';
  return departments.map((d) => d.name).join(', ');
};
