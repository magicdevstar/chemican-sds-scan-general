import { ApiErrorResponse } from '@/interfaces/api/general/errorResponses';
import { generalApi } from '@/lib/api/general';
import { dispatchCheckApiError, MainContext } from '@/store/main/actionsMain';
import { AxiosError } from 'axios';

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
    return await generalApi.postUserSearchCriteria(
      context.state.token,
      payload
    );
  } catch (error) {
    const axiosError = error as AxiosError<ApiErrorResponse>;
    await dispatchCheckApiError(context, axiosError);
  }
};
