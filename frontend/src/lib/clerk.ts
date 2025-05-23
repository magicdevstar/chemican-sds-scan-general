import { Clerk, isClerkAPIResponseError } from '@clerk/clerk-js';
import { enUS, jaJP } from '@clerk/localizations';
import sharedMessages from '@/lib/shared-messages';
import { defineMessages } from './i18n';
import store from '@/store';
import { readIsLoggedIn, readUserLocale } from '@/store/main/getters';
import { i18n } from '@/plugins/vue-i18n';

const m = defineMessages({
  invalidCode: '無効なコードです。もう一度お試しください。',
  tooManyRequests:
    'ログイン試行の回数が上限に達しました。現在、SMS認証コードは一時的に送信できません。しばらく待ってから再試行してください。',
  tooManyFailedAttempts:
    'SMS認証コードの入力回数が上限に達しました。SMS認証を再開するには、もう一度最初からやり直してください。',
  expiredCode:
    'コードの有効期限が切れました（コードは15分間有効です）。もう一度お試しください。',
  emailNotFoundOrWrongPassword:
    'メールアドレスまたはパスワードが間違っています。',
  phoneNumberExists: 'この電話番号はすでに登録されています。',
});

if (!process.env.VUE_APP_CLERK_PUBLISHABLE_KEY) {
  throw new Error('Clerk publishable key is not set');
}

const publishableKey = process.env.VUE_APP_CLERK_PUBLISHABLE_KEY;

const clerk: Clerk = new Clerk(publishableKey);

const isClerkReady = new Promise((resolve) => {
  clerk.load().then(() => {
    resolve(true);
  });
});

let sessionEnded = false;
clerk.addListener((resources) => {
  if (!resources.session && !resources.user && !sessionEnded) {
    // If the session has ended, and we were logged in, set the login state
    // so that we can show the appropriate message on the login screen.
    if (readIsLoggedIn(store)) {
      sessionEnded = true;
      sessionStorage.setItem(
        'loginState',
        JSON.stringify({ tokenInvalidated: true })
      );
    }
  }
});

const getMessageKeyByClerkError = (error: Error | undefined): string => {
  const $t = i18n.tc.bind(i18n);
  const locale = readUserLocale(store);
  const clerkLocale = locale === 'ja-JP' ? jaJP : enUS;
  if (isClerkAPIResponseError(error)) {
    // Possible errors can be found here:
    // https://clerk.com/docs/errors/overview
    switch (error.errors[0].code) {
      case 'form_code_incorrect':
        return $t(m.invalidCode);
      case 'too_many_requests':
        return $t(m.tooManyRequests);
      case 'verification_expired':
        return $t(m.expiredCode);
      case 'verification_failed':
        return $t(m.tooManyFailedAttempts);
      case 'form_identifier_not_found':
      case 'form_password_incorrect':
        return $t(m.emailNotFoundOrWrongPassword);
      case 'form_param_format_invalid':
        return $t(sharedMessages.invalidEmail);
      case 'form_identifier_exists':
        return $t(m.phoneNumberExists);
      default:
        return (
          // Falling back to community translated messages.
          // These are however potentially unstable and can change.
          (clerkLocale.unstable__errors as Record<string, string | undefined>)[
            error.errors[0].code
          ] || $t(sharedMessages.genericError)
        );
    }
  }
  return $t(sharedMessages.genericError);
};

export { clerk as default, isClerkReady, getMessageKeyByClerkError };
