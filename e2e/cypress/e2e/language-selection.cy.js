// Tests for language selection functionality
describe('Language Selection', () => {
  // Intercept language API calls to monitor but not mock
  beforeEach(() => {
    // Monitor language API calls but don't modify them
    cy.intercept('GET', '**/api/v1/me/language').as('getUserLanguage')
    cy.intercept('PUT', '**/api/v1/me/language').as('updateUserLanguage')
  })

  it('sets Japanese as default when browser language is Japanese', () => {
    // Set up with Japanese browser
    cy.visit('/', {
      onBeforeLoad(win) {
        // Set navigator.language to Japanese
        Object.defineProperty(win.navigator, 'language', {
          value: 'ja-JP',
          configurable: true
        })
      }
    })
    
    // Login with standard credentials
    cy.login()
    
    // Navigate to a page that requires auth
    cy.visit('/#/dashboard')
    
    // Wait for language API calls and examine what happened
    cy.wait('@getUserLanguage').then(interception => {
      // If language is not yet set, should make an update call
      if (interception.response.body.language_code === null) {
        cy.wait('@updateUserLanguage').then(updateInterception => {
          expect(updateInterception.request.body.language_code).to.equal('ja-JP')
          
          // Verify Japanese UI elements
          cy.findByTextContent(/ダッシュボード/).should('be.visible')
        })
      } else if (interception.response.body.language_code === 'ja-JP') {
        // Already set to Japanese, verify Japanese UI
        cy.findByTextContent(/ダッシュボード/).should('be.visible')
      }
    })
  })

  it('sets Japanese as default when browser language is Chinese', () => {
    // Log out if logged in (to test with fresh state)
    cy.window().then((win) => {
      win.localStorage.removeItem('token')
    })
    
    // Setup with Chinese browser
    cy.visit('/', {
      onBeforeLoad(win) {
        // Set navigator.language to Chinese
        Object.defineProperty(win.navigator, 'language', {
          value: 'zh-CN',
          configurable: true
        })
      }
    })
    
    // Login with standard credentials
    cy.login()
    
    // Navigate to a page that requires auth
    cy.visit('/#/dashboard')
    
    // Wait for language API calls and examine what happened
    cy.wait('@getUserLanguage').then(interception => {
      // If language is not yet set, should make an update call
      if (interception.response.body.language_code === null) {
        cy.wait('@updateUserLanguage').then(updateInterception => {
          expect(updateInterception.request.body.language_code).to.equal('ja-JP')
          
          // Verify Japanese UI elements
          cy.findByTextContent(/ダッシュボード/).should('be.visible')
        })
      } 
    })
  })

  it('sets English as default when browser language is anything else', () => {
    // Log out if logged in (to test with fresh state)
    cy.window().then((win) => {
      win.localStorage.removeItem('token')
    })
    
    // Setup with French browser (representing "any other language")
    cy.visit('/', {
      onBeforeLoad(win) {
        // Set navigator.language to French
        Object.defineProperty(win.navigator, 'language', {
          value: 'fr-FR',
          configurable: true
        })
      }
    })
    
    // Login with standard credentials
    cy.login()
    
    // Navigate to a page that requires auth
    cy.visit('/#/dashboard')
    
    // Wait for language API calls and examine what happened
    cy.wait('@getUserLanguage').then(interception => {
      // If language is not yet set, should make an update call
      if (interception.response.body.language_code === null) {
        cy.wait('@updateUserLanguage').then(updateInterception => {
          expect(updateInterception.request.body.language_code).to.equal('en-US')
          
          // Verify English UI elements
          cy.findByTextContent(/Dashboard/).should('be.visible')
        })
      } 
    })
  })

  it('persists language preferences across sessions', () => {
    // First, ensure we have a language set by directly using an API call
    // This makes the test independent of previous tests
    cy.login()
    
    // After login, get the token and use it to set language
    cy.window().then((win) => {
      const token = win.localStorage.getItem('token')
      
      // Make a direct API call to set the language to Japanese
      cy.request({
        method: 'PUT',
        url: 'http://localhost:8000/api/v1/me/language',
        headers: {
          'Authorization': `Bearer ${token}`
        },
        body: {
          language_code: 'ja-JP'
        }
      }).then(response => {
        expect(response.status).to.eq(200)
        expect(response.body.language_code).to.eq('ja-JP')
        
        // Log out after setting the language
        win.localStorage.removeItem('token')
        
        // Now log back in with a different browser language
        cy.visit('/', {
          onBeforeLoad(win) {
            // Set browser to a different language
            Object.defineProperty(win.navigator, 'language', {
              value: 'fr-FR', // Different language than what we just set
              configurable: true
            })
          }
        })
        
        // Login with standard credentials
        cy.login()
        
        // Navigate to a page that requires auth
        cy.visit('/#/dashboard')
        
        // Wait for language API call to verify saved preference is used
        cy.wait('@getUserLanguage').then(interception => {
          // Should have our previously set language
          expect(interception.response.body.language_code).to.equal('ja-JP')
          
          // Verify Japanese UI elements despite French browser
          cy.findByTextContent(/ダッシュボード/).should('be.visible')
          
          // No update should happen if already set
          cy.get('@updateUserLanguage.all').should('have.length', 0)
          
          // Now test with English preference by setting it directly
          cy.window().then((newWin) => {
            const newToken = newWin.localStorage.getItem('token')
            
            cy.request({
              method: 'PUT',
              url: 'http://localhost:8000/api/v1/me/language',
              headers: {
                'Authorization': `Bearer ${newToken}`
              },
              body: {
                language_code: 'en-US'
              }
            }).then(response => {
              expect(response.status).to.eq(200)
              expect(response.body.language_code).to.eq('en-US')
              
              // Reload the page to see the changes
              cy.reload()
              
              // Verify English UI elements are now shown
              cy.findByTextContent(/Dashboard/).should('be.visible')
            })
          })
        })
      })
    })
  })
})
