import Vue from 'vue';

import clerk from '@/lib/clerk';

const ClerkPlugin = {
  install(VueInstance: typeof Vue) {
    VueInstance.prototype.$clerk = clerk;
    VueInstance.prototype.$isClerkReady = async () => {
      await clerk.load();
      return true;
    };
  },
};

Vue.use(ClerkPlugin);
