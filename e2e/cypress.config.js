const { defineConfig } = require('cypress');
module.exports = defineConfig({
  e2e: {
    baseUrl: 'http://127.0.0.1:8080',
    setupNodeEvents(on, config) {
      // implement node event listeners here
    },
  },
  chromeWebSecurity: false,
  execTimeout: 10000,
  requestTimeout: 15000,
  defaultCommandTimeout: 10000,
  scrollBehavior: 'center',
});
