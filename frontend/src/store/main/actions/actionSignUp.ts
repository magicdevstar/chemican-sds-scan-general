import { generalApi } from '@/lib/api/general';
import {
  dispatchGetCompany,
  dispatchGetCurrentUser, dispatchLogOut,
  dispatchRouteLoggedIn,
  MainContext
} from '@/store/main/actionsMain';
import { commitAddNotification, commitSetLoggedIn, commitSetLogInError, commitSetToken } from '@/store/main/mutations';
import { saveLocalToken } from '@/utils';

export const actionSignUp = async (
  context: MainContext,
  payload: {
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  password: string;
  company_name: string;
  department: string;
  position: string;
  phone: string;
  g_recaptcha_response: string;
}
) => {
  try {
    await generalApi.signUp(payload);
    commitAddNotification(context, {
      content:
        '入力されたメールアドレスにアカウント登録完了用のメールを送信しました。メールボックスをご確認いただき、24時間以内にアカウント登録完了をお願いいたします。',
      color: 'success',
    });

    const loginResponse = await generalApi.logInGetToken(
      payload.email,
      payload.password
    );
    const token = loginResponse.data.access_token;
    if (token) {
      saveLocalToken(token);
      commitSetToken(context, token);
      commitSetLoggedIn(context, true);
      commitSetLogInError(context, false);
      await dispatchGetCurrentUser(context);
      await dispatchGetCompany(context, {
        companyId: context.state.userProfile?.company_id ?? '',
      });
      await dispatchRouteLoggedIn(context);
    }
  } catch (err) {
    commitSetLogInError(context, true);
    commitAddNotification(context, {
      content:
        '新規登録に失敗しました。このアドレスは登録済みの可能性があります。',
      color: 'error',
    });
    await dispatchLogOut(context);
  }
};
