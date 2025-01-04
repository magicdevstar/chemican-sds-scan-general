import {
  CompanyTagCreateRequestBody,
  CompanyTagUpdateRequestBody,
} from '@/interfaces/api/general/company';
import { generalApi } from '@/lib/api/general';
import {
  dispatchCheckApiError,
  dispatchLogOut,
  MainContext,
} from '@/store/main/actionsMain';
import { commitAddNotification } from '@/store/main/mutations';
import { AxiosError } from 'axios';

export const actionGetCompanyTags = async (
  context: MainContext,
  payload: {
    companyId: string;
  }
) => {
  try {
    return await generalApi.getCompanyTag(
      context.state.token,
      payload.companyId
    );
  } catch (error) {
    const axiosError = error as AxiosError;
    await dispatchCheckApiError(context, axiosError);
    if (axiosError?.response?.status === 403) {
      await dispatchLogOut(context);
    }
    throw axiosError;
  }
};

export const actionDeleteCompanyTag = async (
  context: MainContext,
  payload: {
    id: number;
    companyId: string;
  }
) => {
  try {
    const response = await generalApi.deleteCompanyTag(
      context.state.token,
      payload.id,
      payload.companyId
    );
    if (response) {
      commitAddNotification(context, {
        content: 'タグが削除されました',
        color: 'success',
      });
    }
  } catch (error) {
    const axiosError = error as AxiosError;
    await dispatchCheckApiError(context, axiosError);
    if (axiosError?.response?.status === 403) {
      await dispatchLogOut(context);
    }
    throw axiosError;
  }
};

export const actionUpdateCompanyTag = async (
  context: MainContext,
  payload: {
    id: number;
    companyId: string;
    body: CompanyTagUpdateRequestBody;
  }
) => {
  try {
    const response = await generalApi.updateCompanyTag(
      context.state.token,
      payload.id,
      payload.companyId,
      payload.body
    );
    if (response) {
      commitAddNotification(context, {
        content: '更新に成功',
        color: 'success',
      });
    }
  } catch (error) {
    const axiosError = error as AxiosError;
    await dispatchCheckApiError(context, axiosError);
    if (axiosError?.response?.status === 403) {
      await dispatchLogOut(context);
    }
    throw axiosError;
  }
};

export const actionCreateCompanyTag = async (
  context: MainContext,
  payload: {
    payload: CompanyTagCreateRequestBody;
    companyId: string;
  }
) => {
  try {
    const response = await generalApi.createCompanyTag(
      context.state.token,
      payload.companyId,
      payload.payload
    );
    if (response) {
      commitAddNotification(context, {
        content: 'タグが追加されました。',
        color: 'success',
      });
    }
  } catch (error) {
    const axiosError = error as AxiosError;
    // TODO: エラーの種類によってメッセージを変える。もしくはサーバー側のエラーメッセージを表示する
    commitAddNotification(context, {
      content: 'タグは既に存在します。',
      color: 'error',
    });
    if (axiosError?.response?.status === 403) {
      await dispatchLogOut(context);
    }
    throw axiosError;
  }
};
