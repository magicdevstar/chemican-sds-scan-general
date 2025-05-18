import { generalApi } from '@/lib/api/general';
import { dispatchCheckApiError, dispatchLogOut, MainContext } from '../actionsMain';
import { AxiosError } from 'axios';
import { ApiErrorResponse } from '@/interfaces/api/general/errorResponses';
import { CompanyWhitelistIpCreateRequestBody } from '@/interfaces/api/general/company';
import { commitAddNotification } from '../mutations';
import { defineMessages } from '@/lib/i18n';

const m = defineMessages({
  ipAddressAdded: 'IPアドレスを追加しました',
  ipAddressDeleted: 'IPアドレスを削除しました',
});

export const actionGetCompanyWhitelistIp = async (
    context: MainContext,
    payload: {
      companyId: string;
    }
  ) => {
    try {
      return await generalApi.getCompanyWhitelistIp(
        context.state.token,
        payload.companyId
      );
    } catch (error) {
      const axiosError = error as AxiosError<ApiErrorResponse>;
      await dispatchCheckApiError(context, axiosError);
      if (axiosError?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw axiosError;
    }
  };

  export const actionGetClientIp = async (context: MainContext) => {
    try {
      return await generalApi.getClientIp(context.state.token);
    } catch (error) {
      const axiosError = error as AxiosError<ApiErrorResponse>;
      await dispatchCheckApiError(context, axiosError);
      throw axiosError;
    }
  };

  export const actionCreateCompanyWhitelistIp = async (
    context: MainContext,
    payload: {
      payload: CompanyWhitelistIpCreateRequestBody;
      companyId: string;
    }
  ) => {
    const response = await generalApi.createCompanyWhitelistIp(
      context.state.token,
      payload.companyId,
      payload.payload
    );
    if (response) {
      commitAddNotification(context, {
        messageKey: m.ipAddressAdded,
        color: 'success',
      });
    }
  };

  export const actionDeleteCompanyWhitelistIp = async (
    context: MainContext,
    payload: {
      companyId: string;
      ipAddress: string;
    }
  ) => {
    try {
      const response = await generalApi.deleteCompanyWhitelistIp(
        context.state.token,
        payload.companyId,
        payload.ipAddress
      );
      if (response) {
        commitAddNotification(context, {
          messageKey: m.ipAddressDeleted,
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