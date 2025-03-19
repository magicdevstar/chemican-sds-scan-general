export interface DeniedSds {
  name: string;
  uuid: string;
}

export interface ApiErrorResponse {
  detail: string;
  denied_sds_list?: DeniedSds[];
}
