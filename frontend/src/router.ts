import Vue from 'vue';
import Router, { NavigationGuardNext, Route } from 'vue-router';

import { usePermissionComposable } from '@/composables/usePermission';
import store from './store';
import { readInitialized, readUserProfile } from './store/main/getters';

Vue.use(Router);

const waitUntilInitialized = () =>
  new Promise((resolve) => {
    if (readInitialized(store)) {
      resolve(true);
    } else {
      store.watch(
        (state) => state.main.initialized,
        (initialized) => {
          if (initialized) {
            resolve(true);
          }
        }
      );
    }
  });

const ensureLoggedIn = async (
  _: Route,
  to: Route,
  next: NavigationGuardNext
) => {
  if (readUserProfile(store) !== null) {
    next();
  } else {
    next({ name: 'login', query: { redirect: to.fullPath } });
  }
};

const ensureLoggedOut = async (
  _: Route,
  __: Route,
  next: NavigationGuardNext
) => {
  if (readUserProfile(store) !== null) {
    next({ name: 'sdsUpload' });
  } else {
    next();
  }
};

function getEnvironmentBasedRedirectUrl(basePath: string): string {
  const baseUrl =
    {
      development: 'http://localhost:8080',
      production: 'https://chemican.com',
      staging: 'https://stg.chemican.com',
    }[process.env.VUE_APP_ENV] || '';

  return baseUrl + basePath;
}

const router = new Router({
  mode: 'hash',
  base: process.env.BASE_URL,
  routes: [
    {
      path: '/',
      component: () => import('./views/layouts/lpLayout/LPLayout.vue'),
      beforeEnter: (to, from, next) => {
        if (to.path === '/') {
          const redirectUrl = getEnvironmentBasedRedirectUrl('/');
          if (
            redirectUrl &&
            process.env.VUE_APP_ENV !== 'development' &&
            process.env.NODE_ENV !== 'development'
          ) {
            window.location.href = redirectUrl;
          } else {
            next();
          }
        } else {
          next();
        }
      },
      children: [
        {
          path: '',
          name: 'top',
          beforeEnter: (to, from, next) => {
            const redirectUrl = getEnvironmentBasedRedirectUrl('/');
            if (
              redirectUrl &&
              process.env.VUE_APP_ENV !== 'development' &&
              process.env.NODE_ENV !== 'development'
            ) {
              window.location.href = redirectUrl;
            } else {
              next();
            }
          },
        },
        {
          path: 'corporate',
          name: 'corporate',
          beforeEnter: (to, from, next) => {
            const redirectUrl = getEnvironmentBasedRedirectUrl('/corporate');
            if (
              redirectUrl &&
              process.env.VUE_APP_ENV !== 'development' &&
              process.env.NODE_ENV !== 'development'
            ) {
              window.location.href = redirectUrl;
            } else {
              next();
            }
          },
        },
        {
          path: 'privacypolicy',
          name: 'privacypolicy',
          component: () =>
            import(
              /* webpackChunkName: "user" */ './views/pages/privacyPolicy/PrivacyPolicyPage.vue'
            ),
        },
        {
          path: 'terms',
          name: 'terms',
          component: () =>
            import(
              /* webpackChunkName: "user" */ './views/pages/termsOfUse/TermsOfUsePage.vue'
            ),
        },
        {
          path: 'login',
          name: 'login',
          beforeEnter: ensureLoggedOut,
          // route level code-splitting
          // this generates a separate chunk (about.[hash].js) for this route
          // which is lazy-loaded when the route is visited.
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/pages/login/LoginPage.vue'
            ),
          props: (route) => ({
            messageText: route.params.messageText,
            messageKey: route.params.messageKey,
            messageType: route.params.messageType,
          }),
        },
        {
          path: '/login/verify/:mode(totp|sms)',
          name: 'loginVerify',
          beforeEnter: ensureLoggedOut,
          component: () =>
            import(
              /* webpackChunkName: "two-factor-verify" */ './views/main/general/LoginVerifyPageComponent.vue'
            ),
          props: (route) => ({
            mode: route.params.mode,
            tfaPhoneNumber: route.params.tfaPhoneNumber,
            resolver: route.params.resolver,
          }),
        },
        {
          path: 'signup/activation',
          name: 'activation',
          component: () =>
            import(
              /* webpackChunkName: "userActivation" */ './views/pages/signUpActivation/UserActivationPage.vue'
            ),
        },
        {
          path: 'signup/complete',
          name: 'signUpComplete',
          component: () =>
            import(
              /* webpackChunkName: "signupComplete" */ './views/pages/signUpComplete/SignUpCompletePage.vue'
            ),
        },
        {
          path: 'signup',
          name: 'signUp',
          beforeEnter: ensureLoggedOut,
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/pages/signUp/SignUpPage.vue'
            ),
        },
        {
          path: 'inquiry',
          name: 'inquiry',
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/pages/inquiry/InquiryPage.vue'
            ),
        },
        {
          path: 'en/contact',
          name: 'contacten',
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/pages/enContact/EnContactPage.vue'
            ),
        },
        {
          path: 'reset-password',
          name: 'resetPassword',
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/pages/resetPassword/ResetPasswordPage.vue'
            ),
        },
        {
          path: 'password-recovery',
          name: 'passwordRecovery',
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/pages/passwordRecovery/PasswordRecoveryPage.vue'
            ),
        },
        {
          path: 'unregister',
          name: 'unregister',
          component: () =>
            import(
              /* webpackChunkName: "user" */ './views/pages/unregister/UnregisterPage.vue'
            ),
        },
      ],
    },
    {
      path: '/dashboard',
      name: 'dashboard',
      component: () =>
        import('./views/layouts/dashboardLayout/DashboardLayout.vue'),
      beforeEnter: ensureLoggedIn,
      children: [
        {
          path: 'sds/upload',
          name: 'sdsUpload',
          component: () =>
            import(
              /* webpackChunkName: "sds-upload" */ './views/pages/sdsUpload/SdsUploadPage.vue'
            ),
          beforeEnter: async (to: Route, from: Route, next) => {
            const {
              hasPermission,
              PERMISSIONS: { SDS_UPLOAD },
            } = usePermissionComposable();
            if (!hasPermission(SDS_UPLOAD)) {
              return next({ name: 'sdsList' });
            } else {
              return next();
            }
          },
        },
        {
          path: 'sds/index',
          name: 'sdsList',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/pages/sdsIndex/SdsIndexPage.vue'
            ),
        },
        {
          path: 'dynamic/list',
          name: 'sdsDynamicList',
          component: () =>
            import(
              /* webpackChunkName: "processing-sds" */ './views/pages/dynamicList/DynamicListPage.vue'
            ),
          beforeEnter: async (to: Route, from: Route, next) => {
            const {
              hasPermission,
              PERMISSIONS: { CHECK_LIST_READ },
            } = usePermissionComposable();
            if (!hasPermission(CHECK_LIST_READ)) {
              return next({ name: 'sdsList' });
            } else {
              return next();
            }
          },
        },
        {
          path: 'dynamic/list/:id',
          name: 'sdsDynamicListResult',
          component: () =>
            import(
              /* webpackChunkName: "processing-sds" */ './views/pages/dynamicListDetail/DynamicListResultPage.vue'
            ),
          beforeEnter: async (to: Route, from: Route, next) => {
            const {
              hasPermission,
              PERMISSIONS: { CHECK_LIST_READ },
            } = usePermissionComposable();
            if (!hasPermission(CHECK_LIST_READ)) {
              return next({ name: 'sdsList' });
            } else {
              return next();
            }
          },
        },
        {
          path: 'sds/index/error',
          name: 'sdsError',
          component: () =>
            import(
              /* webpackChunkName: "error-sds" */ './views/pages/sdsIndexError/SdsIndexErrorPage.vue'
            ),
        },
        {
          path: 'company/departments',
          name: 'companyDepartments',
          component: () =>
            import(
              /* webpackChunkName: "company-departments" */ './views/pages/companyDepartments/CompanyDepartmentsPage.vue'
            ),
        },
        {
          path: 'company/users',
          name: 'companyUsers',
          component: () =>
            import(
              /* webpackChunkName: "company-users" */ './views/pages/companyUsers/CompanyUsersPage.vue'
            ),
        },
        {
          path: 'company/tags',
          name: 'companyTags',
          component: () =>
            import(
              /* webpackChunkName: "company-tags" */ './views/pages/companyTags/CompanyTagsPage.vue'
            ),
        },
        {
          path: 'company/periodic_export',
          name: 'companyPeriodicExport',
          component: () =>
            import(
              /* webpackChunkName: "company-periodic-export" */ './views/pages/companyPeriodicExport/PeriodicExportPage.vue'
            ),
        },
        {
          path: 'company',
          name: 'company',
          component: () =>
            import(
              /* webpackChunkName: "company" */ './views/pages/company/CompanyPage.vue'
            ),
        },
        {
          path: 'company/settings',
          name: 'companySettings',
          component: () =>
            import(
              /* webpackChunkName: "company-settings" */ './views/pages/companySettings/CompanySettingsPage.vue'
            ),
        },
        {
          path: 'user',
          name: 'user',
          component: () =>
            import(
              /* webpackChunkName: "user" */ './views/pages/user/UserPage.vue'
            ),
        },
      ],
    },
    {
      path: '/security',
      name: 'security',
      component: () =>
        import('./views/layouts/securityLayout/SecurityLayout.vue'),
      beforeEnter: async (to: Route, from: Route, next) => {
        const isLoggedIn = await isLogin();
        if (isLoggedIn) {
          next();
        } else {
          next({ name: 'login', query: { redirect: to.fullPath } });
        }
      },
      children: [
        {
          path: 'ip_address_restriction',
          name: 'ipAddressRestriction',
          component: () =>
            import(
              /* webpackChunkName: "ip-address-restriction" */ './views/pages/ipAddressRestriction/IpAddressRestrictionPage.vue'
            ),
        },
      ],
    },
    {
      path: '/2fa/enroll/:mode(totp|sms)',
      name: 'twoFactorSetup',
      beforeEnter: ensureLoggedIn,
      component: () =>
        import(
          /* webpackChunkName: "two-factor-setup" */ './views/main/general/TwoFactorSetup.vue'
        ),
      props: (route) => ({ mode: route.params.mode }), // pass the mode as a prop
    },
    {
      path: '/*',
      redirect: '/',
    },
  ],
  // @ts-ignore
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition;
    }
    if (to.hash) {
      return { selector: to.hash };
    }

    return { x: 0, y: 0 };
  },
});

// Make sure that the app is initialized before executing any routing.
router.beforeEach(async (to, _, next) => {
  await waitUntilInitialized();
  next();
});

export default router;
