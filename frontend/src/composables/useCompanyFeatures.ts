import { computed } from 'vue';
import { store } from '@/store/index';
import { readCompany } from '@/store/main/getters';

const COMPANY_FEATURES = {
  MANAGE_IP_ADDRESS: 'MANAGE_IP_ADDRESS',
  MANAGE_USER_PERMISSION: 'MANAGE_USER_PERMISSION',
  CREATE_CHECKLIST: 'CREATE_CHECKLIST',
} as const;
export type CompanyFeature =
  (typeof COMPANY_FEATURES)[keyof typeof COMPANY_FEATURES];

const inactiveMessage = `追加オプションを購入頂いたお客様がご利用になれます。
お求めの場合は、こちらにお問い合わせください。
chemican-sales@chemican.net`;

export const useCompanyFeatureComposable = () => {
  const companyActiveFeatures = computed(() => {
    return readCompany(store).active_features.map((f) => f.id);
  });

  const isFeatureActive = (required: CompanyFeature) => {
    return companyActiveFeatures.value.includes(required);
  };

  return {
    isFeatureActive,
    COMPANY_FEATURES,
    inactiveMessage,
  };
};
