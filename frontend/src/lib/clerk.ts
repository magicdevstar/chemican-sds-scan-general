import { Clerk } from '@clerk/clerk-js';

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

export { clerk as default, isClerkReady };
