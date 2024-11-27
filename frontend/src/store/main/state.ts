import { Company } from '@/interfaces/vuex/company';
import { DepartmentsState } from '@/interfaces/vuex/department';
import { User } from '@/interfaces/vuex/user';

export interface AppNotification {
  messageKey: string;
  messageValues?: Record<string, string>;
  color?: string;
  showProgress?: boolean;
}

export interface MainState {
  token: string;
  isLoggedIn: boolean | null;
  logInError: boolean;
  userProfile: User;
  company: Company;
  departments: DepartmentsState;
  dashboardMiniDrawer: boolean;
  dashboardShowDrawer: boolean;
  notifications: AppNotification[];
  locale: string;
}
