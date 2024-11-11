import { initialCompanyState } from '@/lib/constructor/vuex/company';
import { NewUser } from '@/lib/constructor/vuex/user';
import { actionsMain } from './actionsMain';
import { getters } from './getters';
import { mutations } from './mutations';
import { MainState } from './state';

const defaultState: MainState = {
  isLoggedIn: null,
  token: '',
  logInError: false,
  company: { ...initialCompanyState },
  departments: [],
  userProfile: { ...NewUser },
  dashboardMiniDrawer: false,
  dashboardShowDrawer: true,
  notifications: [],
  locale: 'ja-JP', // 一旦ベタ書き
};

export const mainModule = {
  state: defaultState,
  mutations,
  actions: { ...actionsMain },
  getters,
};
