const { clerkSetup } = require('@clerk/testing/cypress');
const { defineConfig } = require('cypress');

module.exports = defineConfig({
  e2e: {
    baseUrl: 'http://localhost:8080',
    setupNodeEvents(on, config) {
      return clerkSetup({ config });
    },
  },
  chromeWebSecurity: true, // Required to make cross origin requests to Clerk
  execTimeout: 10000,
  requestTimeout: 15000,
  defaultCommandTimeout: 10000,
  scrollBehavior: 'center',
});
