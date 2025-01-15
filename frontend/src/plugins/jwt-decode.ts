import { jwtDecode } from 'jwt-decode';
import VueRouter from 'vue-router';
import { Store } from 'vuex';
import { State } from '@/store/state';
import { commitAddNotification } from '@/store/main/mutations';

interface TokenValidationResult {
  isValid: boolean;
  token: string | null;
}

export const checkToken = (
  token: string | undefined,
  store: Store<State>,
  router: VueRouter
): TokenValidationResult => {
  if (!token) {
    commitAddNotification(store, {
      content:
        '必要なトークンがセットされていません。再度パスワードの再発行を行ってください。',
      color: 'error',
    });
    router.push({ name: 'passwordRecovery' });
    return { isValid: false, token: null };
  }

  try {
    const decoded: { exp: number } = jwtDecode(token);
    const nowInSeconds = Math.floor(Date.now() / 1000);

    if (decoded.exp < nowInSeconds) {
      commitAddNotification(store, {
        content:
          'トークンの有効期限が切れています、再度パスワード再発行の手続きを行ってください',
        color: 'error',
      });
      router.push({ name: 'passwordRecovery' });
      return { isValid: false, token: null };
    }
  } catch (e) {
    commitAddNotification(store, {
      content:
        'トークンが無効です。再度パスワード再発行の手続きを行ってください。',
      color: 'error',
    });
    router.push({ name: 'passwordRecovery' });
    return { isValid: false, token: null };
  }

  return { isValid: true, token };
};
