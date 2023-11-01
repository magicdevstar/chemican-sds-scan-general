import 'cypress-file-upload';

Cypress.Commands.add('login', (email: string, password: string): void => {
    cy.visit(`${Cypress.env('baseUrl')}/#/login`);
    cy.get('[data-cy=email-input]').type(email);
    cy.get('[data-cy=password-input]').type(password);
    cy.get('[data-cy="login-button"]').should('not.be.disabled').click();
    cy.url().should('eq', `${Cypress.env('baseUrl')}/#/dashboard/sds/upload`);
});
