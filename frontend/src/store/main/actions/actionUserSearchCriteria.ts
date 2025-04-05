import { ApiErrorResponse } from '@/interfaces/api/general/errorResponses';
import { generalApi } from '@/lib/api/general';
import { defineMessages } from '@/lib/i18n';
import { dispatchCheckApiError, MainContext } from '@/store/main/actionsMain';
import { commitAddNotification } from '@/store/main/mutations';
import { AxiosError } from 'axios';

const m = defineMessages({
  searchCriteriaCreated: '検索条件を保存しました',
});

export const actionGetUserSearchCriteria = async (
  context: MainContext,
  payload: {
    userId: string;
    companyId: string;
  }
) => {
  try {
    return await generalApi.getUserSearchCriteria(
      context.state.token,
      payload.companyId,
      payload.userId
    );
  } catch (error) {
    const axiosError = error as AxiosError<ApiErrorResponse>;
    await dispatchCheckApiError(context, axiosError);
  }
};

export const actionCreateUserSearchCriteria = async (
  context: MainContext,
  payload: {
    userId: string;
    companyId: string;
    name: string;
    criteria: Record<string, never>; // TODO: fix types
  }
) => {
  try {
    const response = await generalApi.postUserSearchCriteria(
      context.state.token,
      payload
    );
    commitAddNotification(context, {
      messageKey: m.searchCriteriaCreated,
      color: 'success',
    });
    return response;
  } catch (error) {
    const axiosError = error as AxiosError<ApiErrorResponse>;
    await dispatchCheckApiError(context, axiosError);
  }
};
