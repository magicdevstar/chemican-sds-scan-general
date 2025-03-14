import { ref } from 'vue';

import { Department } from '@/interfaces/model/general/department';
import { User } from '@/interfaces/vuex/user';
import { store } from '@/store/index';
import {
  readAssertedCompanyId,
  readAssertedDepartments,
  readAssertedUserProfile,
} from '@/store/main/getters';
import {
  dispatchGetCurrentUser,
  dispatchUpdateCurrentUser,
  dispatchUpdateCurrentUser2Fa,
  dispatchCreateCompanyUser,
  dispatchDeleteCompanyUser,
  dispatchGetCompanyUsers,
  dispatchRegenerateActivationMail,
  dispatchUpdateCompanyUser,
  dispatchResetCompanyUserPassword,
} from '@/store/main/actionsMain';

export interface CompanyUserFormData {
  email: string;
  firstName: string;
  lastName: string;
  middleName: string;
  departments: Department[];
  position: string;
  phone: string;
  isSubscribe: boolean;
  roleId: number;
}

export const useUserComposable = () => {
  const isLoading = ref<boolean>(false);
  const user: User = { ...readAssertedUserProfile(store) };
  const users = ref<User[]>([]);

  const getCompanyUsers = async (): Promise<void> => {
    users.value.splice(0);

    const response = await dispatchGetCompanyUsers(store, {
      companyId: readAssertedCompanyId(store),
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
            departments: x.departments,
            position: x.position,
            company_id: x.company_id,
            role_id: x.role_id,
            role: x.role,
            created_at: x.created_at,
            is_active: x.is_active,
            is_subscribe: x.is_subscribe,
            tfa_phone_number: x.tfa_phone_number,
            locale: x.locale,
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

  const createCompanyUser = async (
    form: CompanyUserFormData
  ): Promise<void> => {
    await dispatchCreateCompanyUser(store, {
      payload: {
        first_name: form.firstName,
        last_name: form.lastName,
        middle_name: form.middleName,
        email: form.email,
        departments: form.departments.map((d) => d.uuid),
        position: form.position,
        phone: form.phone,
        is_subscribe: form.isSubscribe,
        role_id: form.roleId,
      },
      companyId: readAssertedCompanyId(store),
    });
    await getCompanyUsers();
  };

  const deleteCompanyUser = async (email: string): Promise<void> => {
    await dispatchDeleteCompanyUser(store, {
      companyId: readAssertedCompanyId(store),
      email: email,
    });
    await getCompanyUsers();
  };

  const updateCurrentUser = async (): Promise<void> => {
    isLoading.value = true;
    try {
      await dispatchUpdateCurrentUser(store, {
        first_name: user.first_name,
        last_name: user.last_name,
        middle_name: user.middle_name,
        phone: user.phone,
        position: user.position,
        is_subscribe: user.is_subscribe,
        departments: readAssertedDepartments(store).map((x) => x.uuid),
      });
      await dispatchGetCurrentUser(store);
    } catch (e) {
      console.log(e);
    } finally {
      isLoading.value = false;
    }
  };

  const resetCompanyUserPassword = async (userId: string): Promise<void> => {
    await dispatchResetCompanyUserPassword(store, {
      companyId: readAssertedCompanyId(store),
      userId: userId,
    });
  };

  const updateCurrentUser2Fa = async (data: {
    patch: {
      tfa_phone_number: string;
    };
    noNotification?: boolean;
  }) => {
    isLoading.value = true;
    await dispatchUpdateCurrentUser2Fa(store, {
      noNotification: data.noNotification,
      patch: {
        tfa_phone_number: data.patch.tfa_phone_number,
      },
    });
    await dispatchGetCurrentUser(store);
    isLoading.value = false;
  };

  const updateUser = async (
    userId: string,
    form: Omit<CompanyUserFormData, 'email'>
  ) => {
    isLoading.value = true;
    try {
      await dispatchUpdateCompanyUser(store, {
        companyId: readAssertedCompanyId(store),
        userId: userId,
        firstName: form.firstName,
        lastName: form.lastName,
        middleName: form.middleName,
        position: form.position,
        phone: form.phone,
        is_subscribe: form.isSubscribe,
        departments: form.departments,
        roleId: form.roleId,
      });
    } catch (e) {
      console.log(e);
    } finally {
      isLoading.value = false;
    }
    if (userId === readAssertedUserProfile(store).uuid) {
      await dispatchGetCurrentUser(store);
    }
  };

  return {
    isLoading,
    user,
    users,
    getCompanyUsers,
    regenerateActivationMail,
    resetCompanyUserPassword,
    createCompanyUser,
    updateCurrentUser,
    updateCurrentUser2Fa,
    deleteCompanyUser,
    updateUser,
  };
};
