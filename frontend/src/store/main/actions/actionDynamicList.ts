import { generalApi } from '@/lib/api/general';
import { dispatchCheckApiError, MainContext } from '@/store/main/actionsMain';
import { commitAddNotification } from '@/store/main/mutations';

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
    // @ts-ignore
    await dispatchCheckApiError(context, error);
  }
};

export const actionGetDynamicLists = async (
  context: MainContext,
  payload: {
    page: number;
    limit: number;
  }
) => {
  try {
    return await generalApi.getDynamicLists(
      context.state.token,
      payload.page,
      payload.limit
    );
  } catch (error) {
    // @ts-ignore
    await dispatchCheckApiError(context, error);
  }
};

export const actionGetDynamicListResults = async (
  context: MainContext,
  payload: {
  dynamicListId: number;
}
) => {
  try {
    return await generalApi.getDynamicListResults(
      context.state.token,
      payload.dynamicListId
    );
  } catch (error) {
    // @ts-ignore
    await dispatchCheckApiError(context, error);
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
    // @ts-ignore
    await dispatchCheckApiError(context, error);
  }
};

export const actionRequestDynamicList = async (
  context: MainContext,
  payload: {
  companyName: string;
  description: string;
}
) => {
  try {
    const data = {
      company_name: payload.companyName,
      description: payload.description,
    };
    const response = await generalApi.requestDynamicList(
      context.state.token,
      data
    );
    if (response) {
      commitAddNotification(context, {
        content: 'リスト作成を依頼しました',
        color: 'success',
      });
    }
  } catch (error) {
    // @ts-ignore
    await dispatchCheckApiError(context, error);
  }
};
