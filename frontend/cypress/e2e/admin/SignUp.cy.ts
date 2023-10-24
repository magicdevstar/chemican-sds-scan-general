/// <reference types="cypress" />
describe('signup', () => {
  beforeEach(() => {
    cy.visit(`${Cypress.env('baseUrl')}/#/signup`)
  })

  it('signup form is valid', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAaa!!')

    cy.get('[data-cy="signup-button"]').should('not.be.disabled')
  })

  it('signup form is not valid without email', () => {
    cy.get('[data-cy=email-input]')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAaa!!')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is valid when middle-name is filled', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]').type('John')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAaa!!')

    cy.get('[data-cy="signup-button"]').should('not.be.disabled')
  })

  it('signup form is invalid when first-name is blank', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAaa!!')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when last-name is blank', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAaa!!')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when company-name is blank', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAaa!!')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when department is blank', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAaa!!')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when position is blank', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAaa!!')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when phone is blank', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]')
    cy.get('[data-cy=password-input]').type('11AAaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAaa!!')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when password is blank', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]')
    cy.get('[data-cy=password-comfirmation-input]')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when password without uppercase', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11aaaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('11aaaa!!')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when password without lowercase', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAAA!!')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAAA!!')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when password without digit', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('AAAAaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('AAAAaa!!')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when password without symbol', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaaaa')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAaaaa')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when password and password comfirmation value are different', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaa!!')
    cy.get('[data-cy=password-comfirmation-input]').type('22BBbb@@')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is invalid when password comfirmation is blank', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaa!!')
    cy.get('[data-cy=password-comfirmation-input]')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

  it('signup form is not valid with invalid symbol', () => {
    cy.get('[data-cy=email-input]').type('f-oda@good-mgr.com')
    cy.get('[data-cy=first-name-input]').type('織田')
    cy.get('[data-cy=last-name-input]').type('信長')
    cy.get('[data-cy=middle-name-input]')
    cy.get('[data-cy=company-name-input]').type('株式会社ケミカン')
    cy.get('[data-cy=department-input]').type('開発チーム')
    cy.get('[data-cy=position-input]').type('リーダー')
    cy.get('[data-cy=phone-input]').type('0311111111')
    cy.get('[data-cy=password-input]').type('11AAaa≦≦')
    cy.get('[data-cy=password-comfirmation-input]').type('11AAaa≦≦')

    cy.get('[data-cy="signup-button"]').should('be.disabled')
  })

})
