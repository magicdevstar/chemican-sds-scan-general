import { NavigationGuardNext, Route } from 'vue-router';

import store from '@/store';
import { readIsLoggedIn } from '@/store/main/getters';

export const ensureLoggedIn = async (
  from: Route,
  _: Route,
  next: NavigationGuardNext
) => {
  if (readIsLoggedIn(store)) {
    next();
  } else {
    next({ name: 'login', query: { redirect: from.fullPath } });
  }
};

export const ensureLoggedOut = async (
  from: Route,
  __: Route,
  next: NavigationGuardNext
) => {
  if (readIsLoggedIn(store)) {
    // Redirect to the saved page if it was set, otherwise redirect to the dashboard
    if (
      typeof from.query.redirect === 'string' &&
      from.query.redirect.startsWith('/') // Prevent open redirects
    ) {
      next(from.query.redirect as string);
      return;
    }
    next({ name: 'sdsUpload' });
  } else {
    next();
  }
};
