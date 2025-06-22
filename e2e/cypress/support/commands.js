import '@testing-library/cypress/add-commands';
import 'cypress-iframe';
import Mustache from 'mustache';

const interpolatedIntercept = (opts, data) => {
  const { fixture, ...interceptOpts } = opts;
  cy.log(fixture);
  return cy.fixture(fixture).then((template) => {
    const out = Mustache.render(JSON.stringify(template), data);
    return cy.intercept(interceptOpts, JSON.parse(out));
  });
};

// Custom command to login to the application programmatically
Cypress.Commands.add(
  'login',
  ({
    url = '/#/dashboard/sds/upload',
    email = 'test+client@example.com',
    userId = 'b9c2523b-b135-4e59-bba0-ed7d8f77e0e3',
    companyId = 'b9c2523b-b135-4e59-bba0-ed7d8f77e0e3',
    password = 'Test1!Test1!',
    interceptOpts = {},
  } = {}) => {
    if (process.env.E2E_USE_ACTUAL_CLERK_LOGIN) {
      cy.clerkSignIn({
        strategy: 'password',
        identifier: email,
        password,
      });
    } else {
      const vars = { email, userId, companyId };
      cy.mockBackendAuthentication(email);
      interpolatedIntercept(
        {
          method: 'GET',
          url: 'https://*.clerk.accounts.dev/v1/client*',
          fixture: '2fa/client.json',
          ...interceptOpts,
        },
        vars
      );
      interpolatedIntercept(
        {
          method: 'POST',
          url: 'https://*.clerk.accounts.dev/v1/client/sessions/*/tokens/with_external_id*',
          fixture: '2fa/session-token.json',
          ...interceptOpts,
        },
        vars
      );
      interpolatedIntercept(
        {
          method: 'POST',
          url: 'https://*.clerk.accounts.dev/v1/client/sessions/*/touch*',
          fixture: '2fa/touch.json',
          ...interceptOpts,
        },
        vars
      );
    }
    if (url !== null) {
      cy.visit(url);
    }
  }
);

// This is a custom command to find an element by its text content.
// It is useful when you want to find an element that is broken up into
// multiple elements, but you still want to query for how the text is
// visible on the screen. For example, when a button that has an icon
// and a label, you cannot use `cy.findByText('label')` per say.
Cypress.Commands.add('findByTextContent', (text, ...rest) => {
  const hasText =
    typeof text === 'string'
      ? (node) => node.textContent === text
      : (node) => text.test(node.textContent);
  const matcher = (_content, node) => {
    if (!hasText(node)) {
      return false;
    }
    return Array.from(node?.children || []).every((child) => !hasText(child));
  };
  cy.log('findByTextContent:', text);
  matcher.toString = () => `findByTextContent(${text})`;
  return cy.findByText(matcher, ...rest);
});

// Related to the above command, this command is used to find all elements
Cypress.Commands.add('findAllByTextContent', (text, ...rest) => {
  const hasText =
    typeof text === 'string'
      ? (node) => node.textContent === text
      : (node) => text.test(node.textContent);
  const matcher = (_content, node) => {
    if (!hasText(node)) {
      return false;
    }
    return Array.from(node?.children || []).every((child) => !hasText(child));
  };
  matcher.toString = () => `findAllByTextContent(${text})`;
  return cy.findAllByText(matcher, ...rest);
});

// Helper command to select an input by its label text, based on input structure of forms in Chemican.
// Unfortunately, we're not using `<label>` elements, which makes this workaround necessary.
Cypress.Commands.add('findByTextElementThatActsAsLabel', (text) => {
  cy.findByText(text)
    .next()
    // Find either input either by checking if the next sibling itself is an input or if it has an input child
    .then((element) => {
      let selected = element.is('input') ? element : element.find('input');
      if (selected.length > 1 && selected.first().is(':radio, :checkbox')) {
        // Assume radio buttons or checkboxes, filter by checked
        selected = selected.filter(':checked');
      }
      return selected;
    });
});

Cypress.Commands.add('getLabel', { prevSubject: true }, (chain) => {
  // Get input ID and find the label with the same `for` attribute
  return cy
    .wrap(chain)
    .invoke('attr', 'id')
    .then((id) => {
      return cy.get(`label[for="${id}"]`);
    });
});

// Custom command to drop and reseed the database via `yarn db:restore`
Cypress.Commands.add('dropAndSeedDb', () => {
  // Including 3 retries as sometimes the restore command arbitrarily fails
  const retryCommand = `
    for i in {1..3}; do
      npm run db:restore && break || sleep 3;
    done
  `;

  return cy.exec(retryCommand, { shell: '/bin/bash' });
});

Cypress.Commands.add('setBackendMocks', (mocks, options) => {
  cy.request({
    method: 'POST',
    url: 'http://localhost:8000/api/v1/test/set-mock',
    body: mocks,
    qs: options,
  }).then((response) => {
    expect(response.status).to.eq(200);
    cy.log('Backend mocks set successfully', mocks);
  });
});

// Custom command to clear backend mocks
Cypress.Commands.add('clearBackendMocks', () => {
  cy.request('POST', 'http://localhost:8000/api/v1/test/clear-mocks').then(
    (response) => {
      expect(response.status).to.eq(200);
      cy.log('Backend mocks cleared successfully');
    }
  );
});

// Ensure that the browser language is always set to Japanese
Cypress.on('window:before:load', (win) => {
  Object.defineProperty(win.navigator, 'language', {
    value: 'ja', // Set your desired language
    configurable: true,
  });
  Object.defineProperty(win.navigator, 'languages', {
    value: ['ja'],
    configurable: true,
  });
});

// Custom command to check whether a text is in the emails
Cypress.Commands.add('emailsIncludeText', (textOrRegexp) => {
  cy.readFile('../artifacts/mock_emails.log').then((emails) => {
    cy.log('Looking for text in emails', textOrRegexp);
    const found = emails.includes(textOrRegexp);
    expect(found).to.be.true;
  });
});

Cypress.Commands.add('getEmailText', () => {
  return cy.readFile('../artifacts/mock_emails.log');
});

// Custom command to select toast style notifications
Cypress.Commands.add('findNotificationByText', (text) => {
  return cy.findByRole('status', { name: text });
});

// Custom command to run an SQL query via `psql` and return the result
Cypress.Commands.add('runSql', (query) => {
  return cy
    .exec(
      `PGPASSWORD=postgres psql -h localhost -p 5432 -U postgres -d app_e2e_tests -t -A -c "${query.replace(
        /"/g,
        '\\"'
      )}"`
    )
    .then((response) => {
      cy.log('SQL query executed successfully', query, response);
      return cy.wrap(response.stdout.trim());
    });
});

// This command can be used to mock the Clerk authentication in the backend.
// It will bypass any Clerk authentication and set the user as signed in,
// without requiring the user to exist or log into Clerk.
Cypress.Commands.add('mockBackendAuthentication', (email) => {
  // Find the uuid of the user with the given email
  if (email) {
    cy.log('Mocking backend clerk authentication to user:', email);
    cy.runSql(`SELECT "uuid" FROM "user" WHERE email = '${email}'`).then(
      (response) => {
        console.log('response', response);
        const userId = response;
        cy.setBackendMocks({
          'app.core.auth.get_auth': {
            is_signed_in: true,
            payload: {
              userId,
              __plain: true,
            },
          },
        });
      }
    );
  } else {
    cy.log('Mocking backend clerk authentication to test+client@example.com');
    cy.setBackendMocks({
      'app.core.auth.get_auth': {
        is_signed_in: true,
        payload: {
          userId: 'b9c2523b-b135-4e59-bba0-ed7d8f77e0e3',
          __plain: true,
        },
      },
    });
  }
});

// Adds a user via the signup API call
Cypress.Commands.add('addChemicanUser', (user = {}) => {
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
    'app.core.auth.create_clerk_user': {
      success: true,
    },
  });
  const payload = {
    company_name: 'Test Company',
    department: 'Test Department',
    email: 'test+clerk_test@example.com',
    first_name: 'クライアント',
    g_recaptcha_response: '',
    last_name: 'ユーザー',
    locale: 'ja-JP',
    middle_name: '',
    password: 'Test1!Test1!',
    phone: '+81801234567',
    position: 'Test Position',
    ...user,
  };

  cy.request({
    method: 'POST',
    url: 'http://localhost:8000/api/v1/signup',
    body: payload,
  }).then((response) => {
    expect(response.status).to.eq(200);
    cy.log('User added successfully', response.body);

    // Activate the user
    cy.runSql(
      `UPDATE "user" SET "is_active" = true WHERE email = '${payload.email}'`
    );

    // Clear backend mocks
    cy.clearBackendMocks();
  });
});

Cypress.Commands.add('clearIndexedDB', async () => {
  const databases = await window.indexedDB.databases();

  await Promise.all(
    databases.map(
      ({ name }) =>
        new Promise((resolve, reject) => {
          console.log(`Clearing IndexedDB database: ${name}`);
          const request = window.indexedDB.deleteDatabase(name);

          request.addEventListener('success', resolve);
          // Note: we need to also listen to the "blocked" event
          // (and resolve the promise) due to https://stackoverflow.com/a/35141818
          request.addEventListener('blocked', resolve);
          request.addEventListener('error', reject);
        })
    )
  );
});

Cypress.Commands.add('decodeEscapedCharacter', (text) => {
  return cy.then(() => {
    const escapeMap = {
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#39;',
      '|': '&#124;',
      '~': '&#126;',
      '\\': '&#92;',
      '.': '&#46;',
    };
    const unescapeMap = Object.fromEntries(
      Object.entries(escapeMap).map(([char, esc]) => [esc, char])
    );
    const pattern = new RegExp(Object.keys(unescapeMap).join('|'), 'g');
    return text.replace(pattern, (match) => unescapeMap[match]);
  });
});
