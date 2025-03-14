import { computed, ref } from 'vue';
import {
  CompanyDepartmentCreateRequestBody,
  CompanyDepartmentUpdateRequestBody,
} from '@/interfaces/api/general/company';
import store from '@/store';
import {
  dispatchCreateCompanyDepartment,
  dispatchDeleteCompanyDepartment,
  dispatchGetCompanyDepartments,
  dispatchUpdateCompanyDepartment,
} from '@/store/main/actionsMain';
import {
  readAssertedCompanyId,
  readAssertedDepartments,
  readAssertedUserProfile,
} from '@/store/main/getters';

export const useDepartmentComposable = () => {
  const isFetching = ref(false);
  const isCreating = ref(false);
  const isUpdating = ref(false);
  const isDeleting = ref(false);

  const getCompanyDepartments = async (): Promise<void> => {
    isFetching.value = true;
    try {
      await dispatchGetCompanyDepartments(store, {
        companyId: readAssertedCompanyId(store),
      });
    } catch (e) {
      console.error(e);
    } finally {
      isFetching.value = false;
    }
  };

  const createCompanyDepartment = async (
    data: CompanyDepartmentCreateRequestBody
  ): Promise<void> => {
    isCreating.value = true;
    try {
      await dispatchCreateCompanyDepartment(store, {
        companyId: readAssertedCompanyId(store),
        data,
      });
    } catch (e) {
      console.error(e);
    } finally {
      isCreating.value = false;
    }
  };

  const updateCompanyDepartment = async (
    departmentId: string,
    data: CompanyDepartmentUpdateRequestBody
  ): Promise<void> => {
    isUpdating.value = true;
    try {
      await dispatchUpdateCompanyDepartment(store, {
        companyId: readAssertedCompanyId(store),
        departmentId: departmentId,
        data,
      });
    } catch (e) {
      console.error(e);
    } finally {
      isUpdating.value = false;
    }
  };

  const deleteCompanyDepartment = async (
    departmentId: string
  ): Promise<void> => {
    isDeleting.value = true;
    try {
      await dispatchDeleteCompanyDepartment(store, {
        companyId: readAssertedCompanyId(store),
        departmentId: departmentId,
      });
    } catch (e) {
      console.error(e);
    } finally {
      isDeleting.value = false;
    }
  };

  const companyDepartments = computed(() => readAssertedDepartments(store));

  const ownDepartments = computed(() => {
    const userDepartmentUuidList = readAssertedDepartments(store).map(
      (d) => d.uuid
    );
    const companyDepartments = readAssertedDepartments(store);
    return companyDepartments.filter((d) =>
      userDepartmentUuidList.includes(d.uuid)
    );
  });

  const isOwnDepartment = (departmentId: string): boolean => {
    const userDepartments = readAssertedDepartments(store);
    return userDepartments.some(
      (userDepartment) => userDepartment.uuid === departmentId
    );
  };

  const isOwnDepartmentOrVisibleByRole = (departmentId: string): boolean => {
    const currentUser = readAssertedUserProfile(store);

    if (!currentUser || !currentUser.departments) {
      return false;
    }

    return (
      currentUser.departments.some(
        (userDepartment) => userDepartment.uuid === departmentId
      ) ||
      currentUser.role.permissions.some(
        (permission) => permission.id === 'SDS_EDIT_OTHER_DEPARTMENT'
      )
    );
  };

  const visibleCompanyDepartmentsByOwnOrRole = computed(() => {
    return companyDepartments.value.filter((department) =>
      isOwnDepartmentOrVisibleByRole(department.uuid)
    );
  });

  return {
    isFetching,
    isCreating,
    isUpdating,
    isDeleting,
    getCompanyDepartments,
    createCompanyDepartment,
    updateCompanyDepartment,
    deleteCompanyDepartment,
    companyDepartments,
    ownDepartments,
    isOwnDepartment,
    isOwnDepartmentOrVisibleByRole,
    visibleCompanyDepartmentsByOwnOrRole,
  };
};
