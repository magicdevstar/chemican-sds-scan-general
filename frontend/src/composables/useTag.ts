import { ref } from 'vue';

import { store } from '@/store/index';
import { readCompany } from '@/store/main/getters';
import {
  dispatchUpdateCompanyTag,
  dispatchCreateCompanyTag,
  dispatchDeleteCompanyTag,
  dispatchGetCompanyTags,
} from '@/store/main/actionsMain';
import { Tag } from '@/interfaces/model/general/tag';

export interface CompanyTagFormData {
  id?: number;
  name: string;
  color: number;
}

export const useTagComposable = () => {
  const dialog = ref<boolean>(false);
  const isValidForm = ref<boolean>(false);
  const isLoading = ref<boolean>(false);
  const newTagForm = ref<CompanyTagFormData>({
    name: '',
    color: 0,
  });
  const tags = ref<Array<Tag>>([]);

  const resetForm = (): void => {
    newTagForm.value.name = '';
  };

  const getCompanyTag = async (): Promise<void> => {
    tags.value.splice(0);

    const response = await dispatchGetCompanyTags(store, {
      companyId: readCompany(store)['uuid'],
    });
    if (response) {
      tags.value.push(
        ...response.data.map((x) => {
          return {
            name: x.name,
            id: x.id,
            color: x.color,
            editorDialog: false,
            deleteDialog: false,
          };
        })
      );
    }
  };

  const createCompanyTag = async (form: CompanyTagFormData) => {
    await dispatchCreateCompanyTag(store, {
      payload: {
        name: form.name,
        color: form.color,
      },
      companyId: readCompany(store)['uuid'],
    });
  };

  const deleteCompanyTag = async (id: number): Promise<void> => {
    await dispatchDeleteCompanyTag(store, {
      id: id,
      companyId: readCompany(store)['uuid'],
    });
  };

  const updateCompanyTag = async (
    id: number,
    name: string,
    color: number
  ): Promise<void> => {
    await dispatchUpdateCompanyTag(store, {
      id: id,
      companyId: readCompany(store)['uuid'],
      body: {
        name: name,
        color: color,
      },
    });
  };

  const getJoinedTagName = (index: number) => {
    const tag = tags.value.find((tag: Tag) => tag.id === index);
    return tag ? tag.name : '';
  };

  const getJoinedTagColor = (index: number) => {
    const tag = tags.value.find((tag: Tag) => tag.id === index);
    return tag ? tag.color : '';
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
    getJoinedTagName,
    getJoinedTagColor,
  };
};
