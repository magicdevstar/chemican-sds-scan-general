describe('template spec', () => {
  it('passes', () => {
    cy.visit('/#/login')
    cy.get('input[data-cy="email-input"]').type('test+client@example.com')
    cy.get('input[data-cy="password-input"]').type('Test1!Test1!')
    cy.get('button[data-cy="login-button"]').click()
    cy.findByTextContent(/詳細は使い方ガイドをご確認ください。/).should('be.visible')
    cy.findByTextContent(/SDS登録時の注意事項/).should('be.visible')
  })
})
