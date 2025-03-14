import * as qs from 'qs';

import { apiUrl } from '@/env';
import {
  CompanyDepartmentCreateRequestBody,
  CompanyDepartmentCreateResponse,
  CompanyDepartmentUpdateRequestBody,
  CompanyDepartmentUpdateResponse,
  CompanySdsCountResponse,
  CompanySdsDataResponse,
  CompanySdsIndexResponse,
  CompanySdsShowResponse,
  CompanyShowResponse,
  CompanyUpdateRequestBody,
  CompanyUpdateRequestParams,
  CompanyUserCreateRequestBody,
  CompanyUserCreateResponse,
  CompanyWhitelistIpCreateRequestBody,
  CompanyWhitelistIpCreateResponse,
  CreateCompanySdsRequestBody,
  CreateCompanySdsRequestUnit,
  CreateAttachmentRequestUnit,
  DeleteCompanySdsesRequestBody,
  UpdateCompanySdsRequestBody,
  DownloadCompanySdsesCSVRequestQuery,
  CompanyTagCreateRequestBody,
  CompanyTagCreateResponse,
  CompanyTagUpdateRequestBody,
  UpdateCompanySdsesRequestBody,
  UpdateCompanyUserRequestBody,
  UpdateMe2FaRequestBody,
  UpdateReconfirmationSdsRequestBody,
  GetCompanySdsesRequestQuery,
  ExportCompanySdsesRequest,
  GetCompanySdsesCountRequestQuery,
  UploadCompanySdsesCSVRequestBody,
  DownloadCompanySdsesPDFRequestQuery,
  GetCompanyExportOperationsResponse,
  UploadCompanySdsesCSVResponse,
  CompanyWhiteListIpGetResponse,
  GetCompanyPeriodicExportSetting,
  GetCompanyPeriodicExportSettingDetail,
  CreateCompanyPeriodicExportSettingRequest,
  UpdateCompanyPeriodicExportSettingRequest,
  GetSendableCompanyUser,
  GetUserSearchCriteriaResponse,
  PostUserSearchCriteriaResponse,
  PutUserSearchCriteriaResponse,
  CompanySettingsUpdateRequestBody,
  GetEditHistoriesResponse,
} from '@/interfaces/api/general/company';
import { DepartmentShowResponse } from '@/interfaces/api/general/department';
import {
  CreateDynamicListRequestBody,
  GetDynamicList,
  GetDynamicListResultsRequestBody,
  GetDynamicLists,
  RequestDynamicListRequestBody,
} from '@/interfaces/api/general/dynamicList';
import { DynamicListResultRequestBody } from '@/interfaces/api/general/dynamicListResult';
import {
  InquiryRequestBody,
  QuotationRequestBody,
} from '@/interfaces/api/general/info';
import { SignUpRequestBody } from '@/interfaces/api/general/signIn';
import {
  CompanyUsersShowResponse,
  UserShowResponse,
  UserUpdateRequestBody,
  UserUpdateResponse,
} from '@/interfaces/api/general/user';
import axios, { CancelTokenSource, InternalAxiosRequestConfig } from 'axios';
import store from '@/store';
import { readUserLocale } from '@/store/main/getters';
import {
  UserLanguageUpdate,
  UserLanguageResponse,
} from '@/interfaces/api/general/language';
import { SdsesFilterParams } from '@/composables/useSdsFilter';
import clerk from '../clerk';

let cancelTokenSource: CancelTokenSource | null = null;

const injectLocale = async (config: InternalAxiosRequestConfig) => {
  config.headers.set('locale', readUserLocale(store));
  return config;
};

const api = axios.create({
  baseURL: `${apiUrl}/api/v1`,
});
const publicApi = axios.create({
  baseURL: `${apiUrl}/api/v1`,
});

api.interceptors.request.use(injectLocale, (error) => Promise.reject(error));
api.interceptors.request.use(async (config) => {
  const token = await clerk.session?.getToken({ template: 'with_external_id' });
  const isLoggedIn = clerk.session?.status === 'active';
  if (!token || !isLoggedIn) {
    // Refresh the page to reinitialize auth
    // and redirect the user to the login page.
    window.location.reload();
  }
  config.headers.set('Authorization', `Bearer ${token}`);
  return config;
});
publicApi.interceptors.request.use(injectLocale, (error) =>
  Promise.reject(error)
);

export const generalApi = {
  async inquiry(data: InquiryRequestBody) {
    return publicApi.post('/info/inquiry', data);
  },
  async inquiryEn(data: InquiryRequestBody) {
    return publicApi.post('/info/en/inquiry', data);
  },
  async quotation(data: QuotationRequestBody) {
    return publicApi.post('/info/quotation', data);
  },
  async signUp(data: SignUpRequestBody) {
    return publicApi.post('/signup', data);
  },
  async logInGetToken(username: string, password: string) {
    const params = new URLSearchParams();
    params.append('username', username);
    params.append('password', password);

    return publicApi.post('/login/access-token', params);
  },
  async logout() {
    return api.post('/logout', null);
  },
  async getCompany(companyId: string) {
    return api.get<CompanyShowResponse>(`/companies/${companyId}`);
  },
  async login2FaVerify(idToken: string, tfaToken: string) {
    return publicApi.post('/login/2fa-verify', {
      id_token: idToken,
      tfa_token: tfaToken,
    });
  },
  async updateCompany(
    params: CompanyUpdateRequestParams,
    payload: CompanyUpdateRequestBody
  ) {
    return api.put(`/companies/${params.companyId}`, payload);
  },
  async updateCompanySettings(
    params: CompanyUpdateRequestParams,
    payload: CompanySettingsUpdateRequestBody
  ) {
    return api.put(`/companies/${params.companyId}/settings`, payload);
  },
  async deleteCompany(companyId: string) {
    return api.delete(`/companies/${companyId}`);
  },
  async getCompanyDepartments(companyId: string) {
    return api.get<DepartmentShowResponse>(
      `/companies/${companyId}/departments`
    );
  },
  async createCompanyDepartment(
    companyId: string,
    data: CompanyDepartmentCreateRequestBody
  ) {
    return api.post<CompanyDepartmentCreateResponse>(
      `/companies/${companyId}/departments`,
      data
    );
  },
  async updateCompanyDepartment(
    companyId: string,
    departmentId: string,
    data: CompanyDepartmentUpdateRequestBody
  ) {
    return api.put<CompanyDepartmentUpdateResponse>(
      `/companies/${companyId}/departments/${departmentId}`,
      data
    );
  },
  async deleteCompanyDepartment(companyId: string, departmentId: string) {
    return api.delete(`/companies/${companyId}/departments/${departmentId}`);
  },

  async updateCompanyUser(
    companyId: string,
    userId: string,
    data: UpdateCompanyUserRequestBody
  ) {
    return api.put(`/companies/${companyId}/users/${userId}`, data);
  },

  async resetCompanyUserPassword(companyId: string, userId: string) {
    return api.post(
      `/companies/${companyId}/users/${userId}/reset-password`,
      null
    );
  },

  async getMe() {
    return api.get<UserShowResponse>('/users/me');
  },
  async updateMe(data: UserUpdateRequestBody) {
    return api.put<UserUpdateResponse>('/users/me', data);
  },
  async updateMe2Fa(data: UpdateMe2FaRequestBody) {
    return api.put('/users/me', data);
  },
  async passwordRecovery(email: string) {
    return publicApi.post(`/password-recovery/${email}`);
  },
  async resetPassword(passwordResetToken: string, password: string) {
    return publicApi.post('/reset-password/', {
      new_password: password,
      token: passwordResetToken,
    });
  },
  async verifyToken(token: string): Promise<void> {
    return publicApi.post('/verify-token', {
      token,
    });
  },
  async regenerateActivationMail(data: { email: string }) {
    return publicApi.post('/activation/regeneration', data);
  },
  async activateUser(data: { token: string }) {
    return publicApi.put('/signup/activation', data);
  },
  async getCompanyUsers(companyId: string) {
    return api.get<CompanyUsersShowResponse>(`/companies/${companyId}/users`);
  },
  async getCompanyUserCsv(companyId: string) {
    return api.get(`/companies/${companyId}/users/csv/download`);
  },
  async postCompanyUserCsv(companyId: string, data: FormData) {
    return api.post(`/companies/${companyId}/users/csv/upload`, data);
  },

  async createCompanyUser(
    companyId: string,
    data: CompanyUserCreateRequestBody
  ) {
    return api.post<CompanyUserCreateResponse>(
      `/companies/${companyId}/users`,
      data
    );
  },

  async deleteCompanyUser(companyId: string, email: string) {
    return api.delete(`/companies/${companyId}/users/${email}`);
  },
  async getCompanyUploadUsers(companyId: string) {
    return api.get<Array<UserShowResponse>>(`/companies/${companyId}/users`);
  },
  async getCompanySds(companyId: string, sdsId: string) {
    return api.get<CompanySdsShowResponse>(
      `/companies/${companyId}/sdses/${sdsId}`
    );
  },
  async getUserSearchCriteria(companyId: string, userId: string) {
    return api.get<GetUserSearchCriteriaResponse>(
      `/companies/${companyId}/users/${userId}/search-criteria`
    );
  },
  async postUserSearchCriteria(data: {
    userId: string;
    companyId: string;
    name: string;
    criteria: SdsesFilterParams;
  }) {
    return api.post<PostUserSearchCriteriaResponse>(
      `/companies/${data.companyId}/users/${data.userId}/search-criteria`,
      {
        name: data.name,
        criteria: data.criteria,
      }
    );
  },
  async putUserSearchCriteria(data: {
    companyId: string;
    userId: string;
    searchCriteriaId: string;
    name: string;
  }) {
    return api.put<PutUserSearchCriteriaResponse>(
      `/companies/${data.companyId}/users/${data.userId}/search-criteria/${data.searchCriteriaId}`,
      {
        name: data.name,
      }
    );
  },
  async deleteUserSearchCriteria(data: {
    companyId: string;
    userId: string;
    searchCriteriaId: string;
  }) {
    return api.delete(
      `/companies/${data.companyId}/users/${data.userId}/search-criteria/${data.searchCriteriaId}`
    );
  },

  async getCompanySdses(
    companyId: string,
    data: GetCompanySdsesRequestQuery,
    signal?: AbortSignal
  ) {
    const { sortState, ...body } = data;
    const query = qs.stringify(
      {
        ...body,
        order_by_created_at: sortState?.created_at,
        order_by_revised_at: sortState?.revised_at,
        order_by_name: sortState?.name,
        order_by_status: sortState?.status,
        order_by_assessed_at: sortState?.assessed_at,
        order_by_supplier_confirmed_at: sortState?.supplier_confirmed_at,
      },
      {
        indices: false,
      }
    );

    return api.get<CompanySdsIndexResponse>(
      `/companies/${companyId}/sdses?${query}`,
      { signal }
    );
  },

  async getCompanySdsesCount(
    companyId: string,
    data: GetCompanySdsesCountRequestQuery,
    signal?: AbortSignal
  ) {
    const query = qs.stringify(data, { indices: false });

    return api.get<CompanySdsCountResponse>(
      `/companies/${companyId}/sdses/count?${query}`,
      { signal }
    );
  },
  async getCompanySdsPdf(companyId: string, sdsUuid: string) {
    return api.get<CompanySdsDataResponse>(
      `/companies/${companyId}/sds/${sdsUuid}/pdf`
    );
  },

  async getCompanySdsAttachmentPdf(
    companyId: string,
    sdsUuid: string,
    attachmentUuid: string
  ) {
    return api.get<CompanySdsDataResponse>(
      `/companies/${companyId}/sdses/${sdsUuid}/attachments/${attachmentUuid}`
    );
  },

  async getCompanyExportOperations(companyId: string) {
    return api.get<GetCompanyExportOperationsResponse>(
      `/companies/${companyId}/sdses/export/operations`
    );
  },

  async exportCompanySdses(companyId: string, data: ExportCompanySdsesRequest) {
    return api.post<string>(`/companies/${companyId}/sdses/export`, data);
  },

  async getGcsSignedUrl(
    companyId: string,
    sdsList: Array<CreateCompanySdsRequestUnit>
  ) {
    return api.post<Array<CreateCompanySdsRequestUnit>>(
      `/companies/${companyId}/get_signed_url`,
      sdsList
    );
  },

  async getAttachmentGcsSignedUrl(
    companyId: string,
    sdsId: string,
    attachments: Array<CreateAttachmentRequestUnit>
  ) {
    return api.post<Array<CreateAttachmentRequestUnit>>(
      `/companies/${companyId}/sdses/${sdsId}/attachments/get_signed_url`,
      attachments
    );
  },

  async createSdses(companyId: string, data: CreateCompanySdsRequestBody) {
    return api.post(`/companies/${companyId}/sdses`, data);
  },

  async updateCompanySdses(
    companyId: string,
    data: UpdateCompanySdsesRequestBody
  ) {
    return api.put(`/companies/${companyId}/sdses`, data);
  },

  async deleteCompanySdses(
    companyId: string,
    data: DeleteCompanySdsesRequestBody
  ) {
    return api.put(`/companies/${companyId}/sdses/delete`, data);
  },

  async downloadPdfCount(companyId: string, signal?: AbortSignal) {
    return api.get(`/companies/${companyId}/sdses/download/pdf_count`, {
      signal,
    });
  },

  async downloadCompanySdsesPDF(
    companyId: string,
    data: DownloadCompanySdsesPDFRequestQuery
  ) {
    const query = qs.stringify(data, { indices: false });
    // TODO: クエリーパラメータでは文字数限界が来そうなので、POSTに変更したい
    return api.get(`/companies/${companyId}/sdses/download/pdf?${query}`);
  },

  async downloadCompanySdsesCSV(
    companyId: string,
    data: DownloadCompanySdsesCSVRequestQuery
  ) {
    const query = qs.stringify(data, { indices: false });
    return api.get<Blob>(`/companies/${companyId}/sdses/download/csv?${query}`);
  },

  async uploadCompanySdsesCSV(
    companyId: string,
    data: UploadCompanySdsesCSVRequestBody
  ) {
    return api.patch<UploadCompanySdsesCSVResponse>(
      `/companies/${companyId}/sdses/batch_patch`,
      data
    );
  },

  async updateCompanySds(
    companyId: string,
    sdsId: string,
    formData: UpdateCompanySdsRequestBody
  ) {
    return api.put(`/companies/${companyId}/sdses/${sdsId}`, formData);
  },

  async updateReconfirmationSds(
    companyId: string,
    sdsId: string,
    formData: UpdateReconfirmationSdsRequestBody
  ) {
    return api.put(
      `/companies/${companyId}/sdses/${sdsId}/reconfirmation_sds`,
      formData
    );
  },

  async getCompanyWhitelistIp(companyId: string) {
    return api.get<unknown, CompanyWhiteListIpGetResponse>(
      `/companies/${companyId}/whitelist_ips`
    );
  },

  async createCompanyWhitelistIp(
    companyId: string,
    data: CompanyWhitelistIpCreateRequestBody
  ) {
    return api.post<CompanyWhitelistIpCreateResponse>(
      `/companies/${companyId}/whitelist_ips`,
      data
    );
  },

  async deleteCompanyWhitelistIp(companyId: string, ipAddress: string) {
    return api.delete(`/companies/${companyId}/whitelist_ips/${ipAddress}`);
  },

  async getSendableCompanyUsers(companyId: string) {
    return api.get<GetSendableCompanyUser[]>(
      `/companies/${companyId}/periodic_export/sendable-users`
    );
  },

  async getCompanyPeriodicExportSettings(companyId: string) {
    return api.get<GetCompanyPeriodicExportSetting[]>(
      `/companies/${companyId}/periodic_export/settings`
    );
  },

  async getCompanyPeriodicExportSettingDetail(
    companyId: string,
    settingId: number
  ) {
    return api.get<GetCompanyPeriodicExportSettingDetail>(
      `/companies/${companyId}/periodic_export/settings/${settingId}`
    );
  },

  async createCompanyPeriodicExportSetting(
    companyId: string,
    body: CreateCompanyPeriodicExportSettingRequest
  ) {
    return api.post(`/companies/${companyId}/periodic_export/settings`, body);
  },

  async updateCompanyPeriodicExportSetting(
    companyId: string,
    settingId: number,
    body: UpdateCompanyPeriodicExportSettingRequest
  ) {
    return api.patch(
      `/companies/${companyId}/periodic_export/settings/${settingId}`,
      body
    );
  },

  async deleteCompanyPeriodicExportSetting(
    companyId: string,
    settingId: number
  ) {
    return api.delete(
      `/companies/${companyId}/periodic_export/settings/${settingId}`
    );
  },

  async getClientIp() {
    return api.get('/utils/get-client-ip');
  },
  async getDynamicList(dynamicListId: number) {
    return api.get<GetDynamicList>(`/dynamic_lists/${dynamicListId}`);
  },
  async getDynamicLists(page: number, limit: number, showAll: boolean) {
    const queryParams: { page: number; limit: number; show_all: boolean } = {
      page: page,
      limit: limit,
      show_all: showAll,
    };

    const query = qs.stringify(queryParams, { indices: false });

    return api.get<GetDynamicLists>(`/dynamic_lists?${query}`);
  },
  async getDynamicListResults(
    dynamicListId: number,
    data: GetDynamicListResultsRequestBody
  ) {
    const { sortState, ...body } = data;
    const query = qs.stringify(
      {
        ...body,
        order_by_name: sortState?.name,
        order_by_revised_at: sortState?.revised_at,
        order_by_created_at: sortState?.created_at,
        order_by_updated_at: sortState?.updated_at,
      },
      { indices: false }
    );
    return api.get(`/dynamic_list_results/${dynamicListId}?${query}`);
  },
  async getExportDynamicListResults(dynamicListId: number) {
    return api.get(`/dynamic_list_results/${dynamicListId}/export`, {
      responseType: 'blob',
    });
  },
  async createDynamicList(data: CreateDynamicListRequestBody) {
    return api.post('/dynamic_lists', data);
  },
  async requestDynamicList(data: RequestDynamicListRequestBody) {
    return api.post('/dynamic_lists/request', data);
  },
  async resumeDynamicLists(data: { dynamic_list_ids: number[] }) {
    return api.put('/dynamic_lists/resume', data);
  },
  async suspendDynamicLists(data: { dynamic_list_ids: number[] }) {
    return api.put('/dynamic_lists/suspend', data);
  },

  async getExportCreateSimple(sdsId: string) {
    cancelTokenSource = axios.CancelToken.source();

    try {
      const response = await api.get<ArrayBuffer>(`/create_simple/${sdsId}`, {
        responseType: 'arraybuffer',
        cancelToken: cancelTokenSource.token,
      });

      return response;
    } catch (error) {
      if (axios.isCancel(error)) {
        console.log('Request was cancelled');
      }
      throw error;
    }
  },

  async getExportCreateSimpleV3(sdsId: string) {
    cancelTokenSource = axios.CancelToken.source();

    try {
      const response = await api.get<ArrayBuffer>(
        `/create_simple/v3/${sdsId}`,
        {
          responseType: 'arraybuffer',
          cancelToken: cancelTokenSource.token,
        }
      );

      return response;
    } catch (error) {
      if (axios.isCancel(error)) {
        console.log('Request was cancelled');
      }
      throw error;
    }
  },

  cancelCreateSimpleExportRequest() {
    if (cancelTokenSource) {
      cancelTokenSource.cancel('User cancelled the request');
    }
  },

  cancelCreateSimpleV3ExportRequest() {
    if (cancelTokenSource) {
      cancelTokenSource.cancel('User cancelled the request');
    }
  },

  async createReanalysisSds(data: { sdsId: string; comment: string }) {
    const sdsId = data.sdsId;
    const comment = data.comment;
    return api.post(`/sdses/${sdsId}/reanalysis`, { comment });
  },

  async putDynamicListResult(
    sdsId: string,
    dynamicListId: number,
    dynamicListResult: DynamicListResultRequestBody
  ) {
    return api.put(
      `/dynamic_list_results/${dynamicListId}/${sdsId}`,
      dynamicListResult
    );
  },

  async postDynamicListResult(sdsId: string, dynamicListId: number) {
    return api.post(`/dynamic_list_results/${dynamicListId}/${sdsId}`, {});
  },

  async deleteDynamicListResult(sdsId: string, dynamicListId: number) {
    return api.delete(`/dynamic_list_results/${dynamicListId}/${sdsId}`);
  },

  async createCompanyTag(companyId: string, data: CompanyTagCreateRequestBody) {
    return api.post<CompanyTagCreateResponse>(
      `/companies/${companyId}/tags`,
      data
    );
  },

  async getCompanyTag(companyId: string) {
    return api.get(`/companies/${companyId}/tags`);
  },

  async deleteCompanyTag(id: number, companyId: string) {
    return api.delete(`/companies/${companyId}/tags/${id}`);
  },

  async updateCompanyTag(
    id: number,
    companyId: string,
    data: CompanyTagUpdateRequestBody
  ) {
    return api.put<CompanyTagUpdateRequestBody>(
      `/companies/${companyId}/tags/${id}`,
      data
    );
  },

  async getUserLanguage() {
    return api.get<UserLanguageResponse>('/users/me/language');
  },

  async updateUserLanguage(data: UserLanguageUpdate) {
    return api.put<UserLanguageResponse>('/users/me/language', data);
  },

  async getEditHistories(companyId: string, sdsId: string) {
    return api.get<Array<GetEditHistoriesResponse>>(
      `/companies/${companyId}/sdses/${sdsId}/edit_histories`
    );
  },
};
