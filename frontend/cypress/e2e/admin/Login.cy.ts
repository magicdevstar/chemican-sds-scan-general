/// <reference types="cypress" />

// Welcome to Cypress!
//
// This spec file contains a variety of sample tests
// for a todo list app that are designed to demonstrate
// the power of writing tests in Cypress.
//
// To learn more about how Cypress works and
// what makes it such an awesome testing tool,
// please read our getting started guide:
// https://on.cypress.io/introduction-to-cypress

describe('Login', () => {
  beforeEach(() => {
    // Cypress starts out with a blank slate for each test
    // so we must tell it to visit our website with the `cy.visit()` command.
    // Since we want to visit the same URL at the start of all our tests,
    // we include it in our beforeEach function so that it runs before each test
    cy.visit(`${Cypress.env('baseUrl')}/#/login`)
  })

  it('can login with correct id and password', () => {
    // We use the `cy.get()` command to get all elements that match the selector.
    // Then, we use `should` to assert that there are two matched items,
    // which are the two default items.
    cy.get('[data-cy=email-input]').type(Cypress.env('superuserEmail'))
    cy.get('[data-cy=password-input]').type(Cypress.env('superuserPassword'))

    cy.get('[data-cy="login-button"]').should('not.be.disabled').click()
    cy.url().should('eq', `${Cypress.env('baseUrl')}/#/dashboard/sds/upload`)
  })

  it('cannot login with incorrect id and password', () => {
    // We use the `cy.get()` command to get all elements that match the selector.
    // Then, we use `should` to assert that there are two matched items,
    // which are the two default items.
    cy.get('[data-cy=email-input]').type(Cypress.env('superuserEmail'))
    cy.get('[data-cy=password-input]').type('invalidpassword')

    cy.get('[data-cy="login-button"]').should('not.be.disabled').click()
    cy.url().should('eq', `${Cypress.env('baseUrl')}/#/login`)
  })

  it('cannot login with shorter password', () => {
    cy.get('[data-cy=email-input]').type(Cypress.env('superuserEmail'))
    cy.get('[data-cy=password-input]').type('1Aa!')

    cy.get('[data-cy="login-button"]').should('be.disabled')
    cy.url().should('eq', `${Cypress.env('baseUrl')}/#/login`)
  })
})
