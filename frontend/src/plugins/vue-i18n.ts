import en from '@/locales/en-US.json';
import ja from '@/locales/ja-JP.json';
import { store } from '@/store/index';
import Vue from 'vue';
import VueI18n from 'vue-i18n';
import { readUserLocale } from '@/store/main/getters';

Vue.use(VueI18n);

const messages = {
  'en-US': en,
  'ja-JP': ja,
  // Fallback, in case only the language code is passed
  // to avoid warnings (please always use the full locale).
  en,
  ja,
};

export const i18n = new VueI18n({
  locale: readUserLocale(store) || 'ja-JP',
  numberFormats: {
    'en-US': {
      currency: {
        style: 'currency',
        currency: 'USD',
      },
    },
    'ja-JP': {
      currency: {
        style: 'currency',
        currency: 'JPY',
      },
    },
  },
  messages,
});
