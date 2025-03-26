import { initialCompanyState } from '@/lib/constructor/vuex/company';
import { NewUser } from '@/lib/constructor/vuex/user';
import { actionsMain } from './actionsMain';
import { getters } from './getters';
import { mutations } from './mutations';
import { MainState } from './state';
import { getDefaultLocale } from '@/lib/locales';

const defaultState: MainState = {
  isLoggedIn: null,
  token: '',
  company: { ...initialCompanyState },
  departments: [],
  userProfile: { ...NewUser },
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
