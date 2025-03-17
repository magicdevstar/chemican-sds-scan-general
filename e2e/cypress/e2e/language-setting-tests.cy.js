// language-setting-tests.cy.js
describe('Language Setting Tests', () => {
  beforeEach(() => {
    // Reset the database before each test
    cy.dropAndSeedDb();
    // Clear any mocks
    cy.clearBackendMocks();
  });

  // Helper function to sign up a new user
  const signUpUser = (email, password) => {
    // Set backend mocks for recaptcha and email sending
    cy.setBackendMocks({
      'app.api.api_v1.endpoints.general.signup.create_recaptcha_assessment': {
        risk_analysis: {
          score: 0.9,
        },
      },
      'app.api.api_v1.endpoints.general.signup.send_email': {
        status: 'success',
      },
    });

    cy.visit('/#/signup');

    // Enter signup credentials - using exact same selectors as smoke tests
    cy.findByTextElementThatActsAsLabel('メールアドレス').type(email);
    cy.findByText('氏名').next().find('input').eq(0).type('Doe');
    cy.findByText('氏名').next().find('input').eq(1).type('John');
    cy.findByTextElementThatActsAsLabel('企業名').type('Test Company');
    cy.findByTextElementThatActsAsLabel('部署名').type('Test Department');
    cy.findByTextElementThatActsAsLabel(/役職・職位/).type('Test Position');
    cy.findByTextElementThatActsAsLabel('連絡先電話番号').type('0801234567');
    cy.findByTextElementThatActsAsLabel('パスワード').type(password);
    cy.findByTextElementThatActsAsLabel('パスワード(確認用)').type(password);
    cy.findByTextContent(/に同意に同意する/)
      .prev()
      .click();

    // Click on the recaptcha checkbox within its iframe
    cy.frameLoaded('.recaptcha-wrapper iframe[src*="recaptcha"]');
    cy.iframe('.recaptcha-wrapper iframe[src*="recaptcha"]')
      .first()
      .find('.recaptcha-checkbox-border')
      .click();
    cy.findByRole('button', { name: /ケミカンを無料で使う/ })
      .should('be.visible')
      .and('not.be.disabled')
      .click();

    cy.findByTextContent(/登録用メールが送信されました/).should('be.visible');
    cy.findByRole('button', { name: /ケミカンを無料で使う/ }).should(
      'not.exist'
    );

    // Activate the user directly in the database
    cy.runSql(`UPDATE "user" SET "is_active" = TRUE WHERE "email" = '${email}';`)
      .then(() => {
        cy.log(`User ${email} activated directly in database`);
      });
  };

  // Helper function for logging in based on language
  const loginUser = (email, password, language) => {
    cy.visit('/#/login');
    
    // Use appropriate selectors based on language
    if (language === 'ja-JP' || language === 'zh-CN') {
      // Japanese selectors (also used for Chinese)
      cy.findByTextElementThatActsAsLabel('メールアドレス').type(email);
      cy.findByTextElementThatActsAsLabel('パスワード').type(password);
      cy.findByRole('button', { name: /ログイン/ }).click();
    } else {
      // English selectors (default for other languages)
      cy.findByTextElementThatActsAsLabel('Email Address').type(email);
      cy.findByTextElementThatActsAsLabel('Password').type(password);
      cy.findByRole('button', { name: /Login/ }).click();
    }
    
    cy.wait(1000);
  };  
  
  it('loads correctly with different browser languages', () => {
    // Create a helper function to test with a specific browser language
    const testWithBrowserLanguage = (language, description) => {
      cy.log(`Testing with browser language: ${language} (${description})`);
    
      // Set browser language
      cy.setCookie('lang', language);
  
      // Generate a unique email for this test
      const email = `test_${language.replace('-', '_')}_${Date.now()}@example.com`;
      const password = 'Test1!Test1!';
      
      // Sign up with new user using our signUpUser function
      signUpUser(email, password);
      
      // Login with the newly created user
      loginUser(email, password, language);
      
      cy.visit('/#/dashboard');
      
      cy.wait(3000);
      
      cy.get('body').then($body => {
        const bodyText = $body.text();

        switch (language) {
          case 'zh-CN':
            cy.findByTextContent(/フリープランを利用中/).should('exist');
            
            // Switch language to English
            // Click on the translate icon button to open language menu
            cy.get('button').find('.mdi-translate').click();
            cy.findByText('English').click();
            cy.wait(1000);
            
            // Check if UI contains English texts
            cy.findByTextContent(/Current plan: Free Plan/).should('exist');
            
            // Log out
            // Click on the settings icon to open user menu
            cy.get('button').find('.mdi-cog-outline').click();
            cy.findByText('Logout').click();
            cy.wait(5000);
            
            // Log in again
            loginUser(email, password, language);

            // Check if UI still contains English texts (verifying persistence)
            cy.visit('/#/dashboard');
            cy.findByTextContent(/Current plan: Free Plan/).should('exist');
            break;
          case 'fr-FR':
            // Check if UI contains English texts (French defaults to English)
            cy.findByTextContent(/Current plan: Free Plan/).should('exist');
            
            // Switch language to Japanese
            // Click on the translate icon button to open language menu
            cy.get('button').find('.mdi-translate').click();
            cy.findByText('日本語').click();
            cy.wait(1000);
            
            // Check if UI contains Japanese texts
            cy.findByTextContent(/フリープランを利用中/).should('exist');
            
            // Log out
            // Click on the settings icon to open user menu
            cy.get('button').find('.mdi-cog-outline').click();
            cy.findByText('ログアウト').click();
            cy.wait(5000);
            
            // Log in again
            loginUser(email, password, language);
            
            // Check if UI still contains Japanese texts (verifying persistence)
            cy.visit('/#/dashboard');
            cy.findByTextContent(/フリープランを利用中/).should('exist');
            break;
          case 'ja-JP':
            // Check if UI contains Japanese texts
            cy.findByTextContent(/フリープランを利用中/).should('exist');
            
            // Switch language to English
            // Click on the translate icon button to open language menu
            cy.get('button').find('.mdi-translate').click();
            cy.findByText('English').click();
            cy.wait(1000);
            
            // Check if UI contains English texts
            cy.findByTextContent(/Current plan: Free Plan/).should('exist');
            
            // Log out
            // Click on the settings icon to open user menu
            cy.get('button').find('.mdi-cog-outline').click();
            cy.findByText('Logout').click();
            cy.wait(5000);
            
            // Log in again
            loginUser(email, password, language);
            
            // Check if UI still contains English texts (verifying persistence)
            cy.visit('/#/dashboard');
            cy.findByTextContent(/Current plan: Free Plan/).should('exist');
            break;
          case 'en-US':
            // Check if UI contains English texts
            cy.findByTextContent(/Current plan: Free Plan/).should('exist');
            
            // Switch language to Japanese
            // Click on the translate icon button to open language menu
            cy.get('button').find('.mdi-translate').click();
            cy.findByText('日本語').click();
            cy.wait(1000);
            
            // Check if UI contains Japanese texts
            cy.findByTextContent(/フリープランを利用中/).should('exist');
            
            // Log out
            // Click on the settings icon to open user menu
            cy.get('button').find('.mdi-cog-outline').click();
            cy.findByText('ログアウト').click();
            cy.wait(5000);
            
            // Log in again
            loginUser(email, password, language);
            
            // Check if UI still contains Japanese texts (verifying persistence)
            cy.visit('/#/dashboard');
            cy.findByTextContent(/フリープランを利用中/).should('exist');
            break;
          default:
            cy.log('Could not detect language, but UI loaded');
            break;
        }
        expect(bodyText.length).to.be.greaterThan(100);
      });
    };
    

    testWithBrowserLanguage('zh-CN', 'Chinese');
    testWithBrowserLanguage('fr-FR', 'French');
    testWithBrowserLanguage('ja-JP', 'Japanese');
    testWithBrowserLanguage('en-US', 'English');

    // Success
    cy.log('Browser language detection test completed');
  });
});