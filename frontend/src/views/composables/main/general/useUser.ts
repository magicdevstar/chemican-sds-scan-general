import { ref, reactive } from 'vue';

import { Department } from '@/interfaces/model/general/department';
import { User } from '@/interfaces/vuex/user';
import { store } from '@/store/index';
import { RoleId } from '@/lib/enum';
import { readCompany } from '@/store/main/getters';
import {
  dispatchGetCurrentUser,
  dispatchUpdateCurrentUser,
  dispatchCreateCompanyUser,
  dispatchDeleteCompanyUser,
  dispatchGetCompanyUser,
  dispatchRegenerateActivationMail,
  dispatchUpdateUser,
} from '@/store/main/actionsMain';
import { readUserProfile } from '@/store/main/getters';

export interface CompanyUserFormData {
  email: string;
  firstName: string;
  lastName: string;
  middleName: string;
  department: string;
  departments: Department[];
  position: string;
  phone: string;
  roleId: number;
}

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export const useUserComposable = () => {
  const dialog = ref<boolean>(false);
  const isValidForm = ref<boolean>(false);
  const isLoading = ref<boolean>(false);
  const user: User = { ...readUserProfile(store) };
  const newUserForm = reactive<CompanyUserFormData>({
    firstName: '',
    lastName: '',
    middleName: '',
    email: '',
    department: '',
    departments: [],
    position: '',
    phone: '',
    roleId: RoleId.USER_VIEWER.value
  });
  const users = ref<Array<User & { dialog: boolean; activationDialog: boolean }>>([]);

  const resetForm = (): void => {
    newUserForm.firstName = '';
    newUserForm.lastName = '';
    newUserForm.middleName = '';
    newUserForm.email = '';
    newUserForm.department = '';
    newUserForm.position = '';
    newUserForm.phone = '';
    newUserForm.roleId = RoleId.USER_VIEWER.value;
  };

  const getCompanyUser = async (): Promise<void> => {
    users.value.splice(0);

    const response = await dispatchGetCompanyUser(store, {
      companyId: readCompany(store)['uuid'],
    });
    if (response) {
      users.value.push(
        ...response.data.map((x) => {
          return {
            uuid: x.uuid,
            first_name: x.first_name,
            last_name: x.last_name,
            middle_name: x.middle_name,
            email: x.email,
            phone: x.phone,
            // @deprecated
            department: x.department,
            departments: x.departments,
            position: x.position,
            company_id: x.company_id,
            role_id: x.role_id,
            role: x.role,
            created_at: x.created_at,
            is_active: x.is_active,
            dialog: false,
            activationDialog: false,
          };
        })
      );
    }
  };

  const regenerateActivationMail = async (data: {
    email: string;
  }): Promise<void> => {
    await dispatchRegenerateActivationMail(store, data);
  };

  const createCompanyUser = async (): Promise<void> => {
    dialog.value = false;

    await dispatchCreateCompanyUser(store, {
      payload: {
        first_name: newUserForm.firstName,
        last_name: newUserForm.lastName,
        middle_name: newUserForm.middleName,
        email: newUserForm.email,
        departments: newUserForm.departments.map(d => d.uuid),
        position: newUserForm.position,
        phone: newUserForm.phone,
        role_id: newUserForm.roleId,
      },
      companyId: readCompany(store)['uuid'],
    });
    await getCompanyUser();
    resetForm();
  };

  const deleteCompanyUser = async (email: string): Promise<void> => {
    dialog.value = false;

    await dispatchDeleteCompanyUser(store, {
      companyId: readCompany(store)['uuid'],
      email: email,
    });
    await getCompanyUser();
  };

  const updateCurrentUser = async (): Promise<void> => {
    isLoading.value = true;
    try {
      await dispatchUpdateCurrentUser(store, {
        first_name: user.first_name,
        last_name: user.last_name,
        middle_name: user.middle_name,
        email: user.email,
        phone: user.phone,
        position: user.position,
        departments: user.departments.map((x) => x.uuid),
      });
      await dispatchGetCurrentUser(store);
    } catch (e) {
      console.log(e);
    } finally {
      isLoading.value = false;
    }
  };

  const updateUser = async (data: { userId: string, departments: Department[], roleId: number }): Promise<void> => {
    isLoading.value = true;
    try {
      await dispatchUpdateUser(store, {
        companyId: readCompany(store)['uuid'],
        userId: data.userId,
        departments: data.departments,
        roleId: data.roleId,
      });
    } catch (e) {
      console.log(e);
    } finally {
      isLoading.value = false;
    }
    if (data.userId === readUserProfile(store).uuid) {
      await dispatchGetCurrentUser(store);
    }
    await getCompanyUser();
  };

  return {
    dialog,
    isValidForm,
    isLoading,
    user,
    users,
    newUserForm,
    resetForm,
    getCompanyUser,
    regenerateActivationMail,
    createCompanyUser,
    updateCurrentUser,
    deleteCompanyUser,
    updateUser,
  };
};
