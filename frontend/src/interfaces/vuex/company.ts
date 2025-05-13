export interface Company {
  name: string;
  uuid: string;
  phone: string;
  plan_id: number;
  attachment_limit_id: number;
  uploaded_file_number: number;
  customer_id: string;
  subscription_id: string;
  next_paid_at: Date | null;
  renewed_at: Date | null;
  subscribed_at: Date | null;
  active_features: ActiveFeature[];
  sds_expiration_years: number | null;
}

export type ActiveFeature = {
  id: string;
  name: string;
};
