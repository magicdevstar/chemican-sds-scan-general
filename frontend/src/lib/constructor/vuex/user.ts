import { User } from '@/interfaces/vuex/user';
import { RoleId } from '@/lib/enum';

export const NewUser: User = {
  uuid: '',
  first_name: '',
  last_name: '',
  middle_name: '',
  email: '',
  company_id: '',
  role_id: RoleId.USER_VIEWER.value,
  role: {
    name: '',
    permissions: [],
  },
  is_active: false,
  phone: '',
  departments: [],
  position: '',
  created_at: '',
};
