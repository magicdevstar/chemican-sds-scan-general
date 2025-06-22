import { setupClerkTestingToken } from '@clerk/testing/cypress';

// Basic smoke tests for critical application flows
describe('Smoke Tests', () => {
  beforeEach(() => {
    // Drop and reseed the database before each test
    cy.dropAndSeedDb();

    // Setup clerk testing tokens which bypasses bot protection
    // required for automatic testing.
    setupClerkTestingToken();
  });

  it('signs up a new user', () => {
    // Set backend mocks for recaptcha and email sending
    cy.setBackendMocks({
      'app.api.api_v1.endpoints.general.signup.create_recaptcha_assessment': {
        risk_analysis: {
          score: 0.9,
        },
      },
      // Instead of spamming new records in the Clerk test environment, we mock the
      // response to simulate the creation of a new user. This mock can be removed
      // to test the actual Clerk signup flow end-to-end.
      'app.core.auth.create_clerk_user': {
        status: 'success',
      },
    });
    // Mock email sending to save them as artifact instead
    cy.request('POST', 'http://localhost:8000/api/v1/test/mock-email', {
      path: 'app.api.api_v1.endpoints.general.signup.send_email',
    });

    cy.visit('/#/signup');

    const email = 'test2@example.com';

    // Enter signup credentials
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

    cy.findByRole('button', { name: /ケミカンを無料で使う/ })
      .should('be.visible')
      .and('not.be.disabled')
      .click();

    cy.findByTextContent(/登録用メールが送信されました/).should('be.visible');
    cy.findByRole('button', { name: /ケミカンを無料で使う/ }).should(
      'not.exist'
    );

    // Read the mail and extract the initial password to do the first login
    cy.getEmailText().then((emailText) => {
      cy.log('Email text:', emailText);
      // Extract the password reset URL from the Email
      const password = emailText.match(/初期パスワード: (.*)<br>/)[1];
      const activationLink = emailText.match(
        /[a-zA-Z0-9:/]*\/#\/signup\/activation\?token=[A-Za-z0-9._-]+/
      )[0];
      cy.log(`Extracted password: ${password}`);
      cy.log(`Activation link: ${activationLink}`);

      // Visit the activation link
      cy.visit(activationLink);
      cy.findByTextContent(/アカウント登録完了しました！/).should('be.visible');
      cy.log(`User ${email} activated successfully`);

      // Verify the signup was successful, by attempting to log in
      // Since we're mocking the Clerk user creation, we can only
      // login programmatically to bypass the clerk user retrieval.
      // Still the next section confirms that the user has been
      // successfully created in the Chemican database.
      cy.login({ email });
      cy.reload();

      // Verify navigation to SDS Index page or a known post-login element
      cy.findByTextContent(/SDS登録時の注意事項/).should('be.visible');
    });
  });

  it('handles password reset', () => {
    const emailAddress = 'test+clerk_test@example.com';
    cy.setBackendMocks({
      'app.core.auth.update_clerk_user_password': {
        success: true,
      },
    });
    // Mock the email sending to save them as artifact instead
    cy.request('POST', 'http://localhost:8000/api/v1/test/mock-email', {
      path: 'app.api.api_v1.endpoints.general.login.send_email',
    });

    // Initiate the password reset flow from the login screen
    cy.visit('/#/login');
    cy.findByRole('button', { name: /パスワードを忘れた方はこちら/ }).click();
    cy.findByTextElementThatActsAsLabel('メールアドレス').type(emailAddress);

    // Examine the email and extract the password reset URL
    cy.findByRole('button', { name: /パスワードを再発行/ }).click();
    cy.findByText(
      /入力されたメールアドレスにパスワード再発行のメールを送信しました/
    ).should('be.visible');
    cy.emailsIncludeText('[ケミカン]パスワードのリセット - ユーザー様');
    cy.getEmailText().then((emailText) => {
      cy.log('Email text:', emailText);
      // Extract the password reset URL from the Email
      const passwordResetUrl = emailText.match(
        /#\/reset-password\?token=[A-Za-z0-9._-]+/
      )[0];
      // Make the URL relative to the base URL
      cy.visit(passwordResetUrl);
    });

    // Enter new password
    cy.findByTextElementThatActsAsLabel('パスワード').type('Test2!Test2!');
    cy.findByTextElementThatActsAsLabel('パスワード(確認用)').type(
      'Test2!Test2!'
    );
    cy.findByRole('button', { name: /パスワード/ }).click();
    cy.findByText(/パスワードのリセット処理が完了しました/).should(
      'be.visible'
    );

    // Log in with the new password
    cy.intercept('POST', 'http://localhost:8000/api/v1/login/access-token').as(
      'loginRequest'
    );
    cy.visit('/#/login');
    cy.findByTextElementThatActsAsLabel('メールアドレス').type(emailAddress);

    // WARNING: Since the Clerk password update was mocked, we need to use the old password.
    // This last bit does hence not represent a true end-to-end test case. However, since there
    // is no way to idempotently reset the Clerk password, we currently have no other choice.
    cy.findByTextElementThatActsAsLabel('パスワード').type('Test1!Test1!');
    cy.findByRole('button', { name: /ログイン/ }).click();

    // Verify navigation to SDS Index page or a known post-login element
    cy.findByTextContent(/SDS登録時の注意事項/).should('be.visible');
  });

  it('logs in and checks the dashboard', () => {
    // NOTE: This test tests against the actual Clerk test environment.
    // All other tests mock the authentication to minimize side effects.
    cy.visit('/#/login');

    // Enter login credentials
    cy.findByTextElementThatActsAsLabel('メールアドレス').type(
      'test+clerk_test@example.com'
    );
    cy.findByTextElementThatActsAsLabel('パスワード').type('Test1!Test1!');
    cy.findByRole('button', { name: /ログイン/ }).click();

    // Verify navigation to SDS Index page or a known post-login element
    cy.findByTextContent(/SDS登録時の注意事項/).should('be.visible');
  });

  it('logs in with 2FA and checks the dashboard', () => {
    cy.visit('/#/login');

    if (!process.env.E2E_USE_ACTUAL_CLERK_LOGIN) {
      // Set up the Clerk mocks for 2FA
      cy.intercept('POST', 'https://*.clerk.accounts.dev/v1/client/sign_ins*', {
        fixture: '2fa/sign-ins.json',
      });
      cy.intercept(
        'POST',
        'https://*.clerk.accounts.dev/v1/client/sign_ins/*/prepare_second_factor*',
        { fixture: '2fa/prepare-second-factor.json' }
      );
      cy.intercept(
        'POST',
        'https://*.clerk.accounts.dev/v1/client/sign_ins/*/attempt_second_factor*',
        { fixture: '2fa/attempt-second-factor.json' }
      );
    }

    // Enter login credentials
    cy.findByTextElementThatActsAsLabel('メールアドレス').type(
      'test+client@example.com'
    );
    cy.findByTextElementThatActsAsLabel('パスワード').type('Test1!Test1!');
    cy.findByRole('button', { name: /ログイン/ }).click();

    // Verify the 2FA page is displayed
    cy.findByTextContent(/二要素認証/).should('be.visible');

    // Set login intercepts
    cy.login({ url: null });

    // Switch to phone code method
    cy.findByRole('button', { name: /SMSコードを使う/ }).click();

    // Find the otp input field and type the code
    cy.get('input[data-cy="totp-input"]')
      .first()
      .should('be.visible')
      .type('424242');

    // Check if we're logged in now (higher timeout since it's fetching quite some data initially)
    cy.findByTextContent(/SDS登録時の注意事項/, { timeout: 20000 }).should(
      'be.visible'
    );
  });

  it('logs out correctly', () => {
    cy.login({ interceptOpts: { times: 1 } }); // Only mock once, so the logout can be tested after the refresh

    if (!process.env.E2E_USE_ACTUAL_CLERK_LOGIN) {
      // Mock the logout request
      cy.intercept('POST', 'https://*.clerk.accounts.dev/v1/client/sessions*', {
        statusCode: 200,
      });
    }

    // Click the logout button
    cy.get('button[data-cy="user-menu-button"]').click();

    cy.findByTextContent(/ログアウト/).click();

    // Verify that the user is redirected to the login page
    cy.url().should('include', '/login');
    cy.findAllByText(/ログイン/).should('be.visible');
    cy.get('button[data-cy="login-button"]').should('be.visible');
    cy.findByTextContent(/ログアウトしました/).should('be.visible');

    // Verify we can not navigate back to the dashboard
    cy.visit('/#/dashboard/sds/upload');
    cy.url().should('include', '/#/login?redirect=%2Fdashboard%2Fsds%2Fupload');
  });

  it('allows navigating pages', () => {
    cy.login();

    // Navigate to the SDS list page
    cy.findByRole('tab', { name: /SDS一覧/ }).click();
    cy.findByRole('columnheader', { name: '製品名' }).should('be.visible');

    // Navigate to the SDS upload page
    cy.findByRole('tab', { name: /チェックリスト/ }).click();
    cy.findByTextContent(/リストチェック完了/).should('be.visible');

    // Navigate to the 要確認SDS page
    cy.findByRole('tab', { name: /要確認SDS/ }).click();
    cy.findByRole('table').should('be.visible');

    // Navigate to the SDS upload page
    cy.findByRole('tab', { name: /SDS登録/ }).click();
    cy.findByTextContent(/PDFをアップロード/).should('be.visible');

    // Navigate to the company page
    cy.get('button[data-cy="user-menu-button"]').click();
    cy.findByRole('menu').within(() => {
      cy.findByRole('menuitem', { name: /企業ページ/ }).click();
    });
    cy.findByText('基本情報').click();
    cy.findByTextElementThatActsAsLabel('企業名').should('exist');
    cy.findByTextContent(/現在のプラン/).should('be.visible');

    // Navigate to the whitelist IPs page
    cy.get('button[data-cy="user-menu-button"]').click();
    cy.findByRole('menu').within(() => {
      cy.findByRole('menuitem', { name: /セキュリティ設定/ }).click();
    });
    cy.findByTextContent(/ホワイトリストIPアドレス登録時の注意事項/).should(
      'be.visible'
    );

    // Navigate to the department management page
    cy.get('button[data-cy="user-menu-button"]').click();
    cy.findByRole('menu').within(() => {
      cy.findByRole('menuitem', { name: /部署一覧/ }).click();
    });
    cy.findByText(/部署名/).should('be.visible');

    // Navigate to the user list page
    cy.get('button[data-cy="user-menu-button"]').click();
    cy.findByRole('menu').within(() => {
      cy.findByRole('menuitem', { name: /ユーザー一覧/ }).click();
    });
    cy.findByRole('table').should('be.visible');

    // Navigate to the user page
    cy.get('button[data-cy="user-menu-button"]').click();
    cy.findByRole('menu').within(() => {
      cy.findByRole('menuitem', { name: /マイページ/ }).click();
    });
    cy.findByTextElementThatActsAsLabel('姓').should('be.visible');

    // Navigate to the tag management page
    cy.get('button[data-cy="user-menu-button"]').click();
    cy.findByRole('menu').within(() => {
      cy.findByRole('menuitem', { name: /タグ一覧/ }).click();
    });
    cy.findByRole('columnheader', { name: /タグ名/ }).should('be.visible');
  });

  it('handles single SDS upload', () => {
    cy.login();
    cy.setBackendMocks({
      // Activate the google cloud storage mock
      'app.crud.crud_storage.put_signed_url':
        'http://localhost:8000/mock-gcs-url',
      // Mock the slack notification request
      'requests.post': { status: 'success' },
    });

    // Intercept the mocked gcs upload request and return a successful response
    cy.intercept('PUT', 'http://localhost:8000/mock-gcs-url', {
      statusCode: 200,
      body: {
        message: 'File uploaded successfully',
      },
    }).as('uploadRequest');

    // Basic verification for SDS upload UI
    cy.findByTextContent(/PDFをアップロード/).should('be.visible');
    cy.findByTextContent(/ファイルを選択してアップロード/).should('be.visible');
    // Check if a file upload dialog is opened
    cy.get('input[type="file"]').should('exist');
    cy.get('input[type="file"]').selectFile(
      'cypress/fixtures/files/ethanol.pdf',
      { force: true }
    );
    // Check if the file is uploaded successfully
    cy.findByTextContent(/ethanol.pdf/).should('be.visible');
    cy.findByTextContent(
      /下記ファイルをアップロードしてよろしいですか？/
    ).should('be.visible');
    cy.findByRole('button', { name: /登録/ }).click();

    // Wait for the upload request to complete
    cy.wait('@uploadRequest');
  });

  it('handles basic checklist page functionality', () => {
    cy.login({ url: '/#/dashboard/dynamic/list' });

    // Verify key elements on Dynamic List page
    cy.findByTextContent(/リスト作成/).should('be.visible');
    cy.findByTextContent(/フィルター/).should('be.visible');
    cy.findByTextContent(/リストチェック完了/).should('be.visible');

    // Verify the filter pane
    cy.findByRole('button', { name: /フィルター/ }).click();
    cy.get('div[data-cy="filter-pane"]')
      .should('be.visible')
      .within(() => {
        const labels = [
          'リスト名',
          '概要',
          '最終更新日',
          '作成日',
          'ステータス',
          '作成者',
        ];

        labels.forEach((label) => {
          cy.findByTextElementThatActsAsLabel(label)
            .first()
            .scrollIntoView()
            .should('be.visible');
        });
      });
  });

  it('handles basic SDS list functionality', () => {
    // Mock the clerk user retrieval which is used to decorate
    // the company users response with TFA info.
    cy.setBackendMocks({
      'app.core.auth.get_clerk_users_by_uuid': [],
    });
    // Set up SDS list request interception, so we can wait for it
    cy.intercept(
      'GET',
      new RegExp('http://localhost:8000/api/v1/companies/.*/sdses')
    ).as('sdsListRequest');

    cy.login({ url: '/#/dashboard/sds/index' });

    // Verify key elements on SDS List page
    cy.findByTextContent(/SDS一覧/).should('be.visible');
    cy.findByRole('button', { name: 'フィルター' }).should('be.visible');
    cy.findByRole('button', { name: 'マイフィルター' }).should('be.visible');
    cy.findByRole('button', { name: /エクスポート/ }).should('be.visible');
    cy.findByRole('button', { name: /検索する/ }).should('be.visible');
    cy.findByLabelText(/検索できます/).should('be.exist');

    cy.findByRole('button', { name: 'フィルター' }).click();
    cy.get('div[data-cy="filter-pane"]')
      .should('be.visible')
      .within(() => {
        const labels = [
          'SDS名',
          '製品名',
          '製品コード',
          '製造者',
          'SDS改訂日',
          'PDFアップロード日',
          '分析ステータス',
          '担当ユーザー',
          'タグ',
          '部署',
        ];

        labels.forEach((label) => {
          cy.findByTextContent(label)
            .should('be.visible')
            .next()
            .find('input')
            .should('be.visible');
        });
      });

    cy.findByRole('table').should('be.visible');
    cy.findAllByRole('row')
      .first()
      .scrollIntoView()
      .within(() => {
        cy.findByRole('columnheader', { name: /SDS名/ }).should('exist');
        cy.findByRole('columnheader', { name: /製品名/ }).should('exist');
        cy.findByRole('columnheader', { name: /製造者/ }).should('exist');
        cy.findByRole('columnheader', { name: '分析ステータス' }).should(
          'exist'
        );
        cy.findByRole('columnheader', { name: /SDS改訂日/ }).should('exist');
        cy.findByRole('columnheader', {
          name: /サプライヤーへの確認日/,
        }).should('exist');
        cy.findByRole('columnheader', { name: /改訂ステータス/ }).should(
          'exist'
        );
        cy.findByRole('columnheader', { name: /PDFアップロード日/ }).should(
          'exist'
        );
        cy.findByRole('columnheader', { name: /担当ユーザー/ }).should('exist');
        cy.findByRole('columnheader', { name: /担当部署/ }).should('exist');
        cy.findByRole('columnheader', { name: /タグ/ }).should('exist');
      });

    cy.wait('@sdsListRequest');

    cy.findAllByRole('row').should('have.length.greaterThan', 1);
    cy.findAllByRole('row')
      .eq(2) // Assuming the first row is the header
      .within(() => {
        cy.findByRole('cell', {
          name: /粗製2,5-TDA（精製中間品）\.pdf/,
        }).should('be.exist'); // File name
        cy.findByRole('cell', { name: /粗製2,5-TDA（…/ }).should('exist'); // Product name
        cy.findByRole('cell', { name: /三井化学ファイン株式会社/ }).should(
          'exist'
        ); // Manufacturer
        cy.findByRole('cell', { name: /分析完了/ }).should('exist'); // Status
        cy.findByRole('cell', { name: /2024年10月22日/ }).should('exist'); // SDS revision date
        cy.findByRole('cell', { name: /2025年03月05日/ }).should('exist'); // PDF upload date
        cy.findByRole('cell', { name: /ユーザー クライアント/ }).should(
          'exist'
        ); // Assignee
      });

    // There should be 50 rows in the table +1 header row
    cy.findAllByRole('row').should('have.length', 51);
  });

  it('allows SDS list export', () => {
    // Mock the clerk user retrieval which is used to decorate
    // the company users response with TFA info.
    cy.setBackendMocks({
      'app.core.auth.get_clerk_users_by_uuid': [],
    });

    cy.login({ url: '/#/dashboard/sds/index' });

    // Intercept the export request so we can wait for it
    cy.intercept(
      'GET',
      new RegExp('http://localhost:8000/api/v1/companies/.*/sdses/export')
    ).as('exportRequest');

    cy.findByRole('button', { name: /エクスポート/ }).click();

    cy.findByText(/分析済みのデータをエクスポートしますか？/).should(
      'be.visible'
    );
    cy.findByText('エクスポート対象')
      .should('be.visible')
      .next()
      .findAllByRole('radio')
      .should('have.length', 2);
    cy.findByText('エクスポート種別')
      .should('be.visible')
      .next()
      .findAllByRole('radio')
      .should('have.length', 2);
    cy.findByText('ファイル形式')
      .scrollIntoView()
      .should('be.visible')
      .next()
      .findAllByRole('radio')
      .should('have.length', 3)
      .first()
      .scrollIntoView()
      .click({ force: true });

    cy.findByRole('button', { name: /エクスポートを実行/ })
      .should('be.visible')
      .click();

    cy.wait('@exportRequest');

    cy.findByText(/エクスポートを受け付けました/).should('be.visible');
  });

  it('correctly displays the single SDS drawer', () => {
    // Mock the clerk user retrieval which is used to decorate
    // the company users response with TFA info.
    cy.setBackendMocks({
      'app.core.auth.get_clerk_users_by_uuid': [],
    });

    // Intercept the PDF request since it requires google cloud storage
    cy.readFile('cypress/fixtures/files/ethanol.pdf', 'base64').then((pdf) => {
      cy.intercept(
        'GET',
        'http://localhost:8000/api/v1/companies/*/sds/*/pdf',
        {
          body: {
            data: pdf,
          },
        }
      ).as('pdfRequest');
    });

    cy.login({ url: '/#/dashboard/sds/index' });

    // Click the first item and verify the drawer content
    cy.findByTextContent(/07033250\.pdf/).click();
    // cy.frameLoaded('#webviewer-1'); Currently not possible due to `chromeWebSecurity` setting.
    cy.findByRole('button', { name: '編集' })
      .parents('aside')
      .should('be.visible')
      .as('drawer');
    cy.get('@drawer').within(() => {
      cy.fixture('sds_text_data.json').then((sds) => {
        sds.forEach((text) => {
          cy.findAllByText(text, { timeout: 20000 }).should('exist');
        });
      });
      cy.findByRole('tab', { name: 'チェック項目' }).click();
      cy.findByText('バージョン情報').should('be.visible');
      cy.findByText('チェックリスト').should('be.exist');
    });
  });

  it('handles basic checklist page functionality', () => {
    // Mock the clerk user retrieval which is used to decorate
    // the company users response with TFA info.
    cy.setBackendMocks({
      'app.core.auth.get_clerk_users_by_uuid': [],
    });

    cy.login({ url: '/#/dashboard/dynamic/list' });

    cy.findByText(
      /安衛法 \| 労安法の規制対象物質を含む可能性のあるSDS/
    ).click();
    cy.findByText(/労働安全衛生法/).should('be.visible');
    cy.findByText(/NITE-CHRIP/).should('be.visible');
    cy.findByText(/0件?\/84件?/).should('be.visible'); // Set to /0件/84件/ when i18n is merged.
    cy.findAllByRole('row').should('have.length', 11); // 5 rows + 1 header
  });

  it('displays the company info correctly', () => {
    cy.login({ url: '/#/dashboard/company' });

    cy.findByText('基本情報').click();

    // Verify the company info page
    cy.findByTextElementThatActsAsLabel('企業名')
      .should('exist')
      .and('have.value', '株式会社テスト')
      .type('{selectall}株式会社テスト2');
    cy.findByTextElementThatActsAsLabel('連絡先')
      .should('exist')
      .and('have.value', '03-1111-1111')
      .type('{selectall}03-2222-2222');
    cy.findByTextContent('契約日')
      .should('be.visible')
      .next()
      .should('include.text', 'データが登録されていません');
    cy.findByTextContent('契約更新日')
      .should('be.visible')
      .next()
      .should('include.text', 'データが登録されていません');

    cy.findByRole('button', { name: '更新する' }).click();
    cy.findByText(/企業情報の更新が完了しました/).should('be.visible');

    // Verify the updated company info
    cy.reload();

    cy.findByText('基本情報').click();

    cy.findByTextElementThatActsAsLabel('企業名')
      .should('be.visible')
      .and('have.value', '株式会社テスト2');
    cy.findByTextElementThatActsAsLabel('連絡先')
      .should('be.visible')
      .and('have.value', '03-2222-2222');
  });

  it('handles basic IP whitelisting functionality', () => {
    cy.login({ url: '/#/security/ip_address_restriction' });

    // Verify the whitelist IPs Page
    cy.findByText(/ホワイトIPリストの追加/).should('be.visible');
    cy.findByRole('button', {
      name: /ホワイトIPリストの追加/,
    }).click();
    let ip = '';
    cy.findByRole('dialog')
      .should('be.visible')
      .within(() => {
        cy.findByText(/ホワイトIPリストの追加/).should('be.visible');
        // Extract the IP that is displayed in the dialog
        cy.findByText(/現在のIPアドレス: \d+\.\d+\.\d+\.\d+/)
          .invoke('text')
          .as('ip');
        // Extract the IP
        cy.get('@ip').then((text) => {
          ip = text.split(': ')[1].trim();
          cy.findByLabelText(/IPアドレス/).type(ip);
          cy.findByLabelText(/名前\(管理用\)/).type('Test IP');
          cy.findByRole('button', { name: /作成する/ }).click();
        });
      });
    cy.findByText(/IPアドレスを追加しました/).should('be.visible');
    cy.findByText('Test IP').should('be.visible');
    cy.findAllByRole('row').should('have.length', 2); // 1 row + 1 header
  });

  it('handles basic department management functionality', () => {
    cy.login({ url: '/#/dashboard/company/departments' });

    // Verify the department management page
    cy.findByText(/第0営業部/).should('be.visible');
    cy.findAllByRole('row').should('have.length', 6); // 5 row + 1 header
    cy.findByRole('button', { name: /部署を作成する/ }).click();
    cy.findByRole('dialog')
      .should('be.visible')
      .within(() => {
        cy.findByText('部署を作成').should('be.visible');
        cy.findByTextElementThatActsAsLabel('部署名').type('Test Department');
        cy.findByRole('button', { name: /作成する/ }).click();
      });
    cy.findByText(/部署を作成しました/).should('be.visible');
    cy.findAllByRole('row').should('have.length', 7); // 6 row + 1 header
    cy.findByText('Test Department')
      .should('be.visible')
      .parents('tr')
      .within(() => {
        cy.findAllByRole('button').last().click();
      });
    cy.findByRole('button', { name: /削除する/ }).click();
    cy.findAllByRole('row').should('have.length', 6); // 5 row + 1 header
  });

  it('handles basic own user settings', () => {
    cy.login({ url: '/#/dashboard/user' });

    // Verify the user page
    cy.findByTextElementThatActsAsLabel('姓')
      .should('be.visible')
      .and('have.value', 'ユーザー')
      .type('{selectall}クライアント');

    cy.findByTextElementThatActsAsLabel('名')
      .should('be.visible')
      .and('have.value', 'クライアント');

    cy.findByTextElementThatActsAsLabel('メールアドレス')
      .should('be.visible')
      .and('have.value', 'test+client@example.com');

    cy.findByText('部署')
      .next()
      .within(() => {
        cy.findByTextContent(/第0営業部/).should('be.visible');
      });

    cy.findByTextElementThatActsAsLabel('役職')
      .should('be.visible')
      .and('have.value', 'エンジニア');

    cy.findByTextElementThatActsAsLabel('電話番号')
      .should('be.visible')
      .and('have.value', '03-1234-5678')
      .type(' {backspace}'); // This really shouldn't be necessary but needs to be fixed in the frontend later

    cy.findByTextElementThatActsAsLabel('分析結果メールの配信希望')
      .as('emailCheckbox')
      .getLabel()
      .should('be.visible')
      .and('have.text', '配信しない');

    cy.findByTextElementThatActsAsLabel('権限')
      .should('be.visible')
      .and('have.value', '管理者');

    // Verify the update button
    cy.findByRole('button', { name: '更新する' }).should('be.visible').click();

    // Verify the success message
    cy.findByText(/ユーザー情報を更新しました/).should('be.visible');

    // Verify the updated user info
    cy.reload();

    cy.findByTextElementThatActsAsLabel('姓')
      .should('be.visible')
      .and('have.value', 'クライアント');
  });

  it('handles basic tag management', () => {
    cy.login({ url: '/#/dashboard/company/tags' });

    // Verify the tag management page
    cy.findByText(/初期データ/).should('be.visible');
    cy.findAllByRole('row').should('have.length', 7); // 6 row + 1 header
    cy.findByRole('button', { name: /タグを追加する/ }).click();
    cy.findByRole('dialog')
      .should('be.visible')
      .within(() => {
        cy.findByText('タグ名の追加').should('be.visible');
        cy.findByTextElementThatActsAsLabel('タグ名').type('Test Tag');
        cy.findByRole('button', { name: /作成する/ }).click();
      });
    cy.findByText(/タグが追加されました/).should('be.visible');
    cy.findAllByRole('row').should('have.length', 8); // 7 row + 1 header
    cy.findByText('Test Tag')
      .should('be.visible')
      .parents('tr')
      .within(() => {
        cy.findAllByRole('button').last().click();
      });
    cy.findByRole('button', { name: /削除する/ }).click();
    cy.findAllByRole('row').should('have.length', 7); // 6 row + 1 header
  });
});
