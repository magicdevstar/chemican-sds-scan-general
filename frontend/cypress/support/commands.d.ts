import 'cypress-file-upload';

declare global {
    namespace Cypress {
        interface Chainable {
            login: (email: string, password: string) => void;
        }
    }
}