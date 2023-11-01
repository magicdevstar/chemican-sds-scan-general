/// <reference types="cypress" />

describe('SdsUpload', () => {
  beforeEach(() => {
    cy.visit(`${Cypress.env('baseUrl')}/#/login`)
    cy.get('[data-cy=email-input]').type(Cypress.env('superuserEmail'))
    cy.get('[data-cy=password-input]').type(Cypress.env('superuserPassword'))
    cy.get('[data-cy="login-button"]').click()
  })

  it('is valid pdf', () => {
    cy.get('[data-cy=file-input]').attachFile('test.pdf', { allowEmpty: true});

    cy.get('[data-cy="upload-button"]').should('not.be.disabled')
  })

  it('is invalid pdf', () => {
    cy.get('[data-cy=file-input]').attachFile('test_with_password.pdf', { allowEmpty: true});

    cy.get('[data-cy="sds-upload-alert"]').should('contain', 'パスワードで保護されています')
  })
})
