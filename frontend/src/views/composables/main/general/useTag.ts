import { ref, reactive } from 'vue';

import { store } from '@/store/index';
import { readCompany } from '@/store/main/getters';
import {
  dispatchUpdateCompanyTag,
  dispatchUpdateUserProfile,
  dispatchCreateCompanyTag,
  dispatchDeleteCompanyTag,
  dispatchGetCompanyTag,
} from '@/store/main/actionsMain';

export interface Tag {
  editorDialog: boolean;
  deleteDialog: boolean;
  name: string;
  id: number;
}

export interface CompanyTagFormData {
  name: string
}

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export const useTagComposable = (): any => {
  const dialog = ref<boolean>(false);
  const isValidForm = ref<boolean>(false);
  const isLoading = ref<boolean>(false);
  const newTagForm = reactive<CompanyTagFormData>({
    name: "",
  });
  const tags = ref<Array<Tag>>([]);

  const resetForm = (): void => {
    newTagForm.name = '';
  };

  const getCompanyTag = async (): Promise<void> => {
    tags.value.splice(0);

    const response = await dispatchGetCompanyTag(store, {
      companyId: readCompany(store)['uuid'],
    });
    if (response) {
      tags.value.push(
        ...response.data.map((x) => {
          return {
            name: x.name,
            id: x.id,
            editorDialog: false,
            deleteDialog: false,
          };
        })
      );
    }
  };

  const createCompanyTag = async (): Promise<void> => {
    dialog.value = false;

    await dispatchCreateCompanyTag(store, {
      payload: {
        name: newTagForm.name,
      },
      companyId: readCompany(store)['uuid'],
    });
    await getCompanyTag();
    resetForm();
  };

  const deleteCompanyTag = async (id: number): Promise<void> => {
    dialog.value = false;

    await dispatchDeleteCompanyTag(store, {
      id: id
    });
    await getCompanyTag();
  };

  const updateCompanyTag = async (id: number, name: string): Promise<void> => {
    
    try {
      await dispatchUpdateCompanyTag(store, {
        payload: {
          id: id,
          name: name,
        }
      });

    } catch (e) {
      console.log(e);
    } finally {
      await getCompanyTag();
    }
  }; 

  return {
    dialog,
    isValidForm,
    isLoading,
    tags,
    newTagForm,
    resetForm,
    createCompanyTag,
    getCompanyTag,
    deleteCompanyTag,
    updateCompanyTag,
  };
};
