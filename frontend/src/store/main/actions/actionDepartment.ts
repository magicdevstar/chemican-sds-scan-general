import {
  CompanyDepartmentCreateRequestBody,
  CompanyDepartmentUpdateRequestBody
} from '@/interfaces/api/general/company';
import { generalApi } from '@/lib/api/general';
import { dispatchCheckApiError, dispatchLogOut, MainContext } from '@/store/main/actionsMain';
import { commitAddNotification, commitSetDepartments } from '@/store/main/mutations';

export const actionGetCompanyDepartments = async (context: MainContext, payload: { companyId: string }) => {
  try {
    const response = await generalApi.getCompanyDepartments(
      context.state.token,
      payload.companyId
    );
    if (response.data) {
      commitSetDepartments(context, [...response.data]);
    }
  } catch (error) {
    await dispatchCheckApiError(context, error);
    if (error?.response?.status === 403) {
      await dispatchLogOut(context);
    }
    throw error;
  }
};

export const actionCreateCompanyDepartment = async (
  context: MainContext,
  payload: {
    data: CompanyDepartmentCreateRequestBody;
    companyId: string;
  }
) => {
  try {
    const response = await generalApi.createCompanyDepartment(
      context.state.token,
      payload.companyId,
      payload.data
    );
    if (response) {
      commitAddNotification(context, {
        content: '部署を作成しました',
        color: 'success',
      });
    }
  } catch (error) {
    await dispatchCheckApiError(context, error);
    if (error?.response?.status === 403) {
      await dispatchLogOut(context);
    }
    throw error;
  }
};

export const actionUpdateCompanyDepartment = async (
  context: MainContext,
  payload: {
    companyId: string;
    departmentId: string;
    data: CompanyDepartmentUpdateRequestBody;
  }
) => {
  try {
    const response = await generalApi.updateCompanyDepartment(
      context.state.token,
      payload.companyId,
      payload.departmentId,
      payload.data
    );
    if (response) {
      commitAddNotification(context, {
        content: '部署を更新しました',
        color: 'success',
      });
    }
  } catch (error) {
    await dispatchCheckApiError(context, error);
    if (error?.response?.status === 403) {
      await dispatchLogOut(context);
    }
    throw error;
  }
};

export const actionDeleteCompanyDepartment = async (
  context: MainContext,
  payload: {
  companyId: string;
  departmentId: string;
}) =>  {
  try {
    const response = await generalApi.deleteCompanyDepartment(
      context.state.token,
      payload.companyId,
      payload.departmentId
    );
    if (response) {
      commitAddNotification(context, {
        content: '部署を削除しました',
        color: 'success',
      });
    }
  } catch (error) {
    await dispatchCheckApiError(context, error);
    if (error?.response?.status === 403) {
      await dispatchLogOut(context);
    }
    throw error;
  }
};
