import { ref } from 'vue';
import { CompanyDepartmentCreateRequestBody } from '@/interfaces/api/general/company';
import store from '@/store';
import {
  dispatchCreateCompanyDepartment,
  dispatchDeleteCompanyDepartment,
  dispatchGetCompanyDepartments
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';

export const useDepartmentComposable = () => {
  const isFetching = ref(false);
  const isCreating = ref(false);
  const isDeleting = ref(false);

  const getCompanyDepartments = async (): Promise<void> => {
    isFetching.value = true;
    try {
      await dispatchGetCompanyDepartments(store, {
        companyId: readCompany(store)['uuid'],
      });
    } catch (e) {
      console.error(e);
    } finally {
      isFetching.value = false;
    }
  };

  const createCompanyDepartment = async (data: CompanyDepartmentCreateRequestBody): Promise<void> => {
    isCreating.value = true;
    try {
      await dispatchCreateCompanyDepartment(store, {
        companyId: readCompany(store)['uuid'],
        data,
      });
    } catch (e) {
      console.error(e);
    } finally {
      isCreating.value = false;
    }
  };

  const deleteCompanyDepartment = async (departmentId: string): Promise<void> => {
    isDeleting.value = true;
    try {
      await dispatchDeleteCompanyDepartment(store, {
        companyId: readCompany(store)['uuid'],
        departmentId: departmentId,
      });
    } catch (e) {
      console.error(e);
    } finally {
      isDeleting.value = false;
    }
  };

  return {
    isFetching,
    isCreating,
    isDeleting,
    getCompanyDepartments,
    createCompanyDepartment,
    deleteCompanyDepartment,
  };
};
