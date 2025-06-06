import '@testing-library/cypress/add-commands';
import 'cypress-iframe';

// Custom command to login to the application programmatically
Cypress.Commands.add('login', () => {
  // Make a request to the login endpoint
  cy.request({
    method: 'POST',
    url: 'http://localhost:8000/api/v1/login/access-token',
    form: true,
    body: {
      username: 'test+client@example.com',
      password: 'Test1!Test1!',
    },
  }).then((response) => {
    // Store the token in local storage
    cy.window().then((window) => {
      window.localStorage.setItem('token', response.body.access_token);
    });
  });
});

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
  cy.exec(
    `PGPASSWORD=postgres psql -h localhost -p 5432 -U postgres -d app_e2e_tests -c "${query.replace(
      /"/g,
      '\\"'
    )}"`
  );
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
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#39;",
      "|": "&#124;",
      "~": "&#126;",
      "\\": "&#92;",
      ".": "&#46;",
    };
    const unescapeMap = Object.fromEntries(
      Object.entries(escapeMap).map(([char, esc]) => [esc, char])
    );
    const pattern = new RegExp(Object.keys(unescapeMap).join("|"), "g");
    return text.replace(pattern, (match) => unescapeMap[match]);
  });
});
