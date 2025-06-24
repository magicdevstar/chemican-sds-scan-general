import './commands';

beforeEach(() => {
  // Send a request to clear the mocks after each test
  cy.clearBackendMocks();

  // Clear indexedDB after each test, otherwise firebase
  // auth state will leak between tests
  cy.clearIndexedDB();
});
