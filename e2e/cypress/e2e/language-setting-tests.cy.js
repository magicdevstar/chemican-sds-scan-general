describe('Language Setting Tests', () => {
  beforeEach(() => {
    // Listen for uncaught exceptions and ignore "Company ID is not set" errors
    // This is a workaround for a known issue in our frontend code
    // In our frontend code, when a user logs out,
    // There's a tiny moment in between where the user data is gone but the page hasn't changed yet.
    // This causes the "Company ID is not set" error.
    // This does not affect the normal user operations.
    cy.on('uncaught:exception', (err) => {
      // Return false to prevent the error from failing the test
      if (err.message.includes('Company ID is not set')) {
        return false;
      }
      // For other errors, let them fail the test
      return true;
    });
    // Reset the database before each test
    //cy.dropAndSeedDb();
    // Clear any mocks
    cy.clearBackendMocks();
  });

  const signUpUserJp = (email) => {
    cy.log(`[INFO] Using Japanese selectors`);
    cy.findByTextElementThatActsAsLabel('メールアドレス').type(email);
    cy.findByText('氏名').next().find('input').eq(0).type('Doe');
    cy.findByText('氏名').next().find('input').eq(1).type('John');
    cy.findByTextElementThatActsAsLabel('企業名').type('Test Company');
    cy.findByTextElementThatActsAsLabel('部署名').type('Test Department');
    cy.findByTextElementThatActsAsLabel(/役職・職位/).type('Test Position');
    cy.findByTextElementThatActsAsLabel('連絡先電話番号').type('0801234567');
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
  };

  const signUpUserEn = (email) => {
    cy.findByTextElementThatActsAsLabel('Email Address').type(email);
    cy.findByText('Name').next().find('input').eq(0).type('Doe');
    cy.findByText('Name').next().find('input').eq(1).type('John');
    cy.findByTextElementThatActsAsLabel('Company Name').type('Test Company');
    cy.findByTextElementThatActsAsLabel('Department Name').type(
      'Test Department'
    );
    cy.findByTextElementThatActsAsLabel(
      'Position or Title (if none, please specify "None")'
    ).type('Test Position');
    cy.findByTextElementThatActsAsLabel('Contact Phone Number').type(
      '0801234567'
    );
    cy.findByTextContent(/Agree/).prev().click();

    // Click on the recaptcha checkbox within its iframe
    cy.frameLoaded('.recaptcha-wrapper iframe[src*="recaptcha"]');
    cy.iframe('.recaptcha-wrapper iframe[src*="recaptcha"]')
      .first()
      .find('.recaptcha-checkbox-border')
      .click();
    cy.findByRole('button', { name: /Use Chemican for Free/ })
      .should('be.visible')
      .and('not.be.disabled')
      .click();

    cy.findByTextContent(/Registration email has been sent/).should(
      'be.visible'
    );
    cy.findByRole('button', { name: /Use Chemican for Free/ }).should(
      'not.exist'
    );
  };

  // Helper function to sign up a new user
  const signUpUser = (email, language) => {
    cy.log(
      `[STEP] Starting signup process for ${email} with language ${language}`
    );
    // Set backend mocks for recaptcha and email sending
    cy.setBackendMocks({
      'app.api.api_v1.endpoints.general.signup.create_recaptcha_assessment': {
        risk_analysis: {
          score: 0.9,
        },
      },
    });

    cy.request('POST', 'http://localhost:8000/api/v1/test/mock-email', {
      path: 'app.api.api_v1.endpoints.general.signup.send_email',
    });

    cy.visit('/#/signup');

    if (language === 'ja-JP') {
      signUpUserJp(email);
    } else {
      signUpUserEn(email);
    }

    // Activate the user directly in the database
    cy.runSql(
      `UPDATE "user" SET "is_active" = TRUE WHERE "email" = '${email}';`
    ).then(() => {
      cy.log(`User ${email} activated directly in database`);
    });
    cy.log(`[SUCCESS] Signup completed for ${email}`);

    return cy.getEmailText().then((emailText) => {
      cy.log('[DEBUG] Raw email text:', emailText);
      // Extract the password from the Email
      return cy.decodeEscapedCharacter(emailText).then((unescaped) => {
        cy.log('[DEBUG] Unescaped email text:', unescaped);
        // Try both patterns for password extraction
        const patterns = [
          /Your initial password is: (.*?)<br>/,
          /初期パスワード: (.*?)<br>/,
          /Initial password: (.*?)<br>/,
          /Your initial password is:\s*(.*?)(?:<br>|$)/,
          /初期パスワード:\s*(.*?)(?:<br>|$)/
        ];

        let password = null;
        for (const pattern of patterns) {
          const match = unescaped.match(pattern);
          if (match) {
            password = match[1];
            cy.log(`[DEBUG] Found password using pattern: ${pattern}:`, password);
            break;
          } else {
            cy.log(`[DEBUG] Pattern ${pattern} did not match`);
          }
        }

        if (!password) {
          cy.log('[ERROR] Failed to extract password. Email content:', unescaped);
          throw new Error('Could not find password in email text');
        }

        cy.log(`[INFO] Successfully extracted password: ${password}`);
        return cy.wrap(password).as('currentPassword');
      });
    });
  };

  // Helper function for logging in based on language
  const loginUser = (email, language) => {
    cy.log(
      `[STEP] Starting login process for ${email} with language ${language}`
    );
    cy.visit('/#/login');

    // Use appropriate selectors based on language
    if (language === 'ja-JP') {
      cy.log(`[INFO] Using Japanese selectors`);
      // Japanese selectors
      cy.findByTextElementThatActsAsLabel('メールアドレス').type(email);
      cy.get('@currentPassword').then((currentPassword) => {
        cy.log('[DEBUG] Using password for login:', currentPassword);
        cy.findByTextElementThatActsAsLabel('パスワード').type(currentPassword);
      });
      cy.findByRole('button', { name: /ログイン/ }).click();
    } else {
      cy.log(`[INFO] Using English selectors`);
      // English selectors (default for other languages)
      cy.findByTextElementThatActsAsLabel('Email Address').type(email);
      cy.get('@currentPassword').then((currentPassword) => {
        cy.log('[DEBUG] Using password for login:', currentPassword);
        cy.findByTextElementThatActsAsLabel('Password').type(currentPassword);
      });
      cy.findByRole('button', { name: /Login/ }).click();
    }
    cy.log(`[INFO] Login request submitted for ${email}`);
  };

  // Helper function to verify the login process is complete
  const verifyLogin = (language) => {
    cy.log(`[STEP] Verifying login completion for language ${language}`);
    // Wait for redirection to dashboard (common post-login destination)
    cy.url().should('include', '/#/dashboard');
    cy.log(`[INFO] URL verified to contain /#/dashboard`);

    // Verify the user is properly logged in by checking UI elements
    cy.log(`[INFO] Looking for settings icon to verify logged-in state`);
    cy.get('button').find('.mdi-cog-outline').should('be.visible');
    cy.log(`[INFO] Settings icon verified to be visible`);

    // Verify language-specific UI elements
    cy.log(`[INFO] Checking for language-specific UI elements`);
    const languageUI = getExpectedUITextForLanguage(language);
    cy.findByTextContent(languageUI.planText).should('exist');
    cy.findByTextContent(languageUI.loginVerifyText).should('exist');
    cy.log(`[INFO] Verified UI shows text for ${language}`);

    cy.log(`[SUCCESS] Login process fully verified for language ${language}`);
  };

  // Helper function to perform logout action based on language
  const logoutUser = (language) => {
    cy.log(`[STEP] Logging out user for language ${language}`);
    const uiText = getExpectedUITextForLanguage(language);
    cy.get('button').find('.mdi-cog-outline').click();
    cy.findByText(uiText.logoutButtonText).click();
    cy.log(`[INFO] Clicked on logout button for language ${language}`);
  };

  // Helper function to verify the logout process is complete
  const verifyLogout = (language) => {
    cy.log(`[STEP] Verifying logout completion for language ${language}`);
    // Wait for redirection to login page
    cy.url().should('include', '/#/login');
    cy.log(`[INFO] URL verified to contain /#/login`);

    // Wait for login form to be fully loaded
    if (language === 'ja-JP') {
      cy.log(`[INFO] Looking for Japanese login form element`);
      cy.findByTextElementThatActsAsLabel('メールアドレス').should(
        'be.visible'
      );
    } else {
      cy.log(`[INFO] Looking for English login form element`);
      cy.findByTextElementThatActsAsLabel('Email Address').should('be.visible');
    }
    cy.log(`[INFO] Login form verified to be visible`);
    cy.log(`[SUCCESS] Logout process fully verified for language ${language}`);
  };

  // Helper function to determine the default language based on browser language
  const getDefaultLanguageFromBrowser = (language) => {
    if (language === 'ja-JP' || language === 'zh-CN') {
      return 'ja-JP';
    } else {
      return 'en-US';
    }
  };

  // Helper function to set browser language properties on a window object
  const setBrowserLanguage = (win, language) => {
    // Define the languages array based on the primary language
    let languages = [language];

    // Override the navigator properties
    Object.defineProperty(win.navigator, 'languages', {
      value: languages,
      configurable: true,
      writable: true,
    });

    Object.defineProperty(win.navigator, 'language', {
      value: language,
      configurable: true,
      writable: true,
    });
    return languages;
  };

  // Helper function to get the expected UI text to verify based on language
  const getExpectedUITextForLanguage = (language) => {
    // Select appropriate UI text to verify based on language
    if (language === 'ja-JP') {
      return {
        language: 'ja-JP',
        planText: /フリープランを利用中/,
        logoutButtonText: 'ログアウト',
        languageOption: '日本語', // The option to click to switch from Japanese to English
        loginVerifyText: /登録SDS件数/,
      };
    } else {
      return {
        language: 'en-US',
        planText: /Current plan: Free Plan/,
        logoutButtonText: 'Logout',
        languageOption: 'English', // The option to click to switch from English to Japanese
        loginVerifyText: /Registered SDS Count/,
      };
    }
  };

  // Helper function to test language switching and persistence
  const testLanguageSwitching = (browserLanguage, targetLanguage) => {
    // Generate a unique email for this test
    const now = new Date().getTime();
    const email = `language_${browserLanguage.toLowerCase().replace('-', '')}_${now}@example.com`;

    cy.log(`[TEST START] Testing with ${browserLanguage} browser language`);

    // Get the expected default language based on the browser language
    const defaultLanguage = getDefaultLanguageFromBrowser(browserLanguage);
    cy.log(
      `[INFO] Expected default language: ${defaultLanguage} for browser language ${browserLanguage}`
    );

    // STEP 1: Sign up a new user
    cy.log(
      `[STEP 1] Creating new user with default language ${defaultLanguage}`
    );
    signUpUser(email, defaultLanguage).then((password) => {
      cy.log('[DEBUG] Received password from signup:', password);
      cy.wrap(password).as('currentPassword');

      // STEP 2: Login with the newly created user
      cy.log(
        `[STEP 2] Logging in with new user, should use default language ${defaultLanguage}`
      );
      loginUser(email, defaultLanguage);

      // STEP 3: Verify login success and check default language content
      cy.log(`[STEP 3] Verifying login and checking default language content`);
      verifyLogin(defaultLanguage);

      // Verify specific UI text for the default language
      cy.log(`[INFO] Verifying UI shows text for ${defaultLanguage}`);
      cy.findByTextContent(
        getExpectedUITextForLanguage(defaultLanguage).planText
      ).should('exist');

      const defaultLangText =
        defaultLanguage === 'ja-JP' ? 'Japanese' : 'English';
      cy.log(
        `[INFO] Verified default UI shows ${defaultLangText} content as expected`
      );

      // Get expected UI for the target language
      const targetLanguageUI = getExpectedUITextForLanguage(targetLanguage);

      // STEP 4: Switch language to target language via UI
      cy.log(
        `[STEP 4] Switching language to ${targetLanguage === 'ja-JP' ? 'Japanese' : 'English'} via UI`
      );
      cy.get('button').find('.mdi-translate').click();
      cy.findByText(targetLanguageUI.languageOption).click();

      // Verify UI switched to target language
      cy.findByTextContent(targetLanguageUI.planText).should('exist');
      cy.log(
        `[INFO] Verified UI switched to ${targetLanguage === 'ja-JP' ? 'Japanese' : 'English'}`
      );

      // STEP 5: Logout to test persistence
      cy.log(`[STEP 5] Logging out to test language persistence`);
      logoutUser(targetLanguage);

      // Verify logout completed.After log out default language will be shown
      verifyLogout(defaultLanguage);

      // STEP 6: Login again to verify language preference persisted
      cy.log(`[STEP 6] Logging in again to verify language preference persisted`);
      loginUser(email, defaultLanguage);

      // Verify login completed
      verifyLogin(targetLanguageUI.language);

      // STEP 7: Verify language preference persisted
      cy.log(
        `[STEP 7] Verifying UI is still in ${targetLanguage === 'ja-JP' ? 'Japanese' : 'English'} (persisted preference)`
      );
      cy.findByTextContent(targetLanguageUI.planText).should('exist');
      cy.log(
        `[SUCCESS] Verified ${targetLanguage === 'ja-JP' ? 'Japanese' : 'English'} UI is shown after logout/login (preference persisted)`
      );

      // STEP 8: Logout
      cy.log(`[STEP 8] Logging out`);
      logoutUser(targetLanguage);

      // Verify logout completed. After log out default language will be shown
      verifyLogout(defaultLanguage);
    });
  };

  const setLanguageBeforeLoad = (language) => {
    cy.on('window:before:load', (win) => {
      setBrowserLanguage(win, language);
    });
  };

  describe('Test different browser languages', () => {
    it('Browser set to Chinese, defaults to Japanese UI and can be switched to English', () => {
      setLanguageBeforeLoad('zh-CN');
      testLanguageSwitching('zh-CN', 'en-US');
    });
    it('Browser set to French, defaults to English UI and can be switched to Japanese', () => {
      setLanguageBeforeLoad('fr-FR');
      testLanguageSwitching('fr-FR', 'ja-JP');
    });
    it('Browser set to Japanese, defaults to Japanese UI and can be switched to English', () => {
      setLanguageBeforeLoad('ja-JP');
      testLanguageSwitching('ja-JP', 'en-US');
    });
    it('Browser set to English, defaults to English UI and can be switched to Japanese', () => {
      setLanguageBeforeLoad('en-US');
      testLanguageSwitching('en-US', 'ja-JP');
    });
  });

  // Test language switching on login screen (before logging in)
  describe('Test language switching on login screen', () => {
    it('Should be able to switch languages on the login screen before logging in', () => {
      const defaultLanguage = 'ja-JP'; // Assuming Japanese is the default
      const targetLanguage = 'en-US'; // Target to switch to English

      // Visit the login page
      cy.visit('/#/login');
      cy.log('[STEP] Visiting login page with default language');

      // Verify default language content is visible
      const defaultLanguageUI = getExpectedUITextForLanguage(defaultLanguage);
      cy.findByTextElementThatActsAsLabel('メールアドレス').should(
        'be.visible'
      );
      cy.findByRole('button', { name: /ログイン/ }).should('be.visible');
      cy.log(
        '[INFO] Verified default language (Japanese) is initially displayed'
      );

      // Find and click the language switcher
      cy.log('[STEP] Switching language to English on login screen');
      cy.get('button').find('.mdi-translate').click();

      // Select the target language (English)
      const targetLanguageUI = getExpectedUITextForLanguage(targetLanguage);
      cy.findByText(targetLanguageUI.languageOption).click();
      cy.log('[INFO] Clicked on English language option');

      // Verify that the UI has changed to the target language
      cy.findByTextElementThatActsAsLabel('Email Address').should('be.visible');
      cy.findByRole('button', { name: /Login/ }).should('be.visible');
      cy.log('[SUCCESS] Verified UI switched to English successfully');

      // Switch back to default language to verify both directions work
      cy.log('[STEP] Switching language back to Japanese');
      cy.get('button').find('.mdi-translate').click();
      cy.findByText(defaultLanguageUI.languageOption).click();
      cy.log('[INFO] Clicked on Japanese language option');

      // Verify that the UI has changed back to the default language
      cy.findByTextElementThatActsAsLabel('メールアドレス').should(
        'be.visible'
      );
      cy.findByRole('button', { name: /ログイン/ }).should('be.visible');
      cy.log('[SUCCESS] Verified UI switched back to Japanese successfully');

      // Test that the language selection persists after page refresh
      cy.log(
        '[STEP] Switching to English and then refreshing page to test persistence'
      );
      cy.get('button').find('.mdi-translate').click();
      cy.findByText(targetLanguageUI.languageOption).click();

      // Refresh the page
      cy.reload();

      // Verify the language selection persisted through the refresh
      cy.findByTextElementThatActsAsLabel('Email Address').should('be.visible');
      cy.findByRole('button', { name: /Login/ }).should('be.visible');
      cy.log(
        '[SUCCESS] Verified language selection persisted after page refresh'
      );
    });
  });
});
