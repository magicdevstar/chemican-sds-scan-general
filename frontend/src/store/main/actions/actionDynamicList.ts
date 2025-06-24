import { generalApi } from '@/lib/api/general';
import {
  dispatchCheckApiError,
  dispatchLogOut,
  MainContext,
} from '@/store/main/actionsMain';
import { commitAddNotification } from '@/store/main/mutations';
import { SortState } from '@/composables/useSds';
import { AxiosError } from 'axios';
import { GetDynamicListResultsRequestBody } from '@/interfaces/api/general/dynamicList';
import { defineMessages } from '@/lib/i18n';
import { ApiErrorResponse } from '@/interfaces/api/general/errorResponses';

const m = defineMessages({
  requestDynamicListSuccess: 'リスト作成を依頼しました',
  checklistCreated: 'チェックリストを作成しました',
  checklistUpdatesResumed: 'チェックリストの更新を再開しました',
  checklistUpdatesSuspended: 'チェックリストの更新を停止しました',
});

export const actionGetDynamicList = async (
  context: MainContext,
  payload: {
    dynamicListId: number;
  }
) => {
  try {
    return await generalApi.getDynamicList(
      context.state.token,
      payload.dynamicListId
    );
  } catch (error) {
    const axiosError = error as AxiosError<ApiErrorResponse>;
    await dispatchCheckApiError(context, axiosError);
  }
};

export const actionGetDynamicLists = async (
  context: MainContext,
  payload: {
    page: number;
    limit: number;
    showAll: boolean;
  }
) => {
  try {
    return await generalApi.getDynamicLists(
      context.state.token,
      payload.page,
      payload.limit,
      payload.showAll
    );
  } catch (error) {
    const axiosError = error as AxiosError<ApiErrorResponse>;
    await dispatchCheckApiError(context, axiosError);
  }
};

export const actionGetDynamicListResults = async (
  context: MainContext,
  payload: {
    dynamicListId: number;
    data: GetDynamicListResultsRequestBody;
  }
) => {
  const {
    dynamicListId,
    data: { sortState, ...body },
  } = payload;

  const safeSortState: SortState | undefined =
    sortState === null ? undefined : sortState;

  try {
    return await generalApi.getDynamicListResults(
      context.state.token,
      dynamicListId,
      {
        ...body,
        sortState: safeSortState,
      }
    );
  } catch (error) {
    const axiosError = error as AxiosError<ApiErrorResponse>;
    await dispatchCheckApiError(context, axiosError);
  }
};

export const actionGetExportDynamicListResults = async (
  context: MainContext,
  payload: {
    dynamicListId: number;
  }
) => {
  try {
    return await generalApi.getExportDynamicListResults(
      context.state.token,
      payload.dynamicListId
    );
  } catch (error) {
    const axiosError = error as AxiosError<ApiErrorResponse>;
    await dispatchCheckApiError(context, axiosError);
  }
};

export const actionRequestDynamicList = async (
  context: MainContext,
  payload: {
    companyName: string;
    description: string;
    law_regulation_text: string[];
  }
) => {
  try {
    const data = {
      company_name: payload.companyName,
      description: payload.description,
      law_regulation_text: payload.law_regulation_text,
    };
    const response = await generalApi.requestDynamicList(
      context.state.token,
      data
    );
    if (response) {
      commitAddNotification(context, {
        messageKey: m.requestDynamicListSuccess,
        color: 'success',
      });
    }
  } catch (error) {
    const axiosError = error as AxiosError<ApiErrorResponse>;
    await dispatchCheckApiError(context, axiosError);
  }
};

export const actionCreateDynamicList = async (
  context: MainContext,
  payload: {
    lawRegulationIds: string[];
    extractionTargets: string[];
    title: string;
    description: string;
    dbt_types?: string[];
    law_ids?: number[];
    regulation_ids?: number[];
  }
) => {
  try {
    const response = await generalApi.createDynamicList(context.state.token, {
      law_regulation_ids: payload.lawRegulationIds,
      extraction_targets: payload.extractionTargets,
      title: payload.title,
      description: payload.description,
      dbt_types: payload.dbt_types,
      law_ids: payload.law_ids,
      regulation_ids: payload.regulation_ids,
    });
    if (response) {
      commitAddNotification(context, {
        messageKey: m.checklistCreated,
        color: 'success',
      });
    }
  } catch (error) {
    const axiosError = error as AxiosError<ApiErrorResponse>;
    await dispatchCheckApiError(context, axiosError);
    if (axiosError?.response?.status === 403) {
      await dispatchLogOut(context);
    }
    throw axiosError;
  }
};

export const actionResumeDynamicLists = async (
  context: MainContext,
  payload: {
    dynamicListIds: number[];
  }
) => {
  try {
    const response = await generalApi.resumeDynamicLists(context.state.token, {
      dynamic_list_ids: payload.dynamicListIds,
    });
    if (response) {
      commitAddNotification(context, {
        messageKey: m.checklistUpdatesResumed,
        color: 'success',
      });
    }
  } catch (error) {
    const axiosError = error as AxiosError<ApiErrorResponse>;
    await dispatchCheckApiError(context, axiosError);
    if (axiosError?.response?.status === 403) {
      await dispatchLogOut(context);
    }
    throw axiosError;
  }
};

export const actionSuspendDynamicLists = async (
  context: MainContext,
  payload: {
    dynamicListIds: number[];
  }
) => {
  try {
    const response = await generalApi.suspendDynamicLists(context.state.token, {
      dynamic_list_ids: payload.dynamicListIds,
    });
    if (response) {
      commitAddNotification(context, {
        messageKey: m.checklistUpdatesSuspended,
        color: 'success',
      });
    }
  } catch (error) {
    const axiosError = error as AxiosError<ApiErrorResponse>;
    await dispatchCheckApiError(context, axiosError);
    if (axiosError?.response?.status === 403) {
      await dispatchLogOut(context);
    }
    throw axiosError;
  }
};
