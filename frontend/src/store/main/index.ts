import { initialCompanyState } from '@/lib/constructor/vuex/company';
import { getPreferredLocale } from '@/lib/locales';
import { actionsMain } from './actionsMain';
import { getters } from './getters';
import { mutations } from './mutations';
import { MainState } from './state';
import { getDefaultLocale } from '@/lib/locales';

const defaultState: MainState = {
  initialized: false,
  company: { ...initialCompanyState },
  departments: [],
  userProfile: null,
  dashboardMiniDrawer: false,
  dashboardShowDrawer: true,
  notifications: [],
  nonLoggedInUserLocale: getDefaultLocale(), // Initialize with default locale
};

export const mainModule = {
  state: defaultState,
  mutations,
  actions: { ...actionsMain },
  getters,
};
