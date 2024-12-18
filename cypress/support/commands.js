import '@testing-library/cypress/add-commands'

// This is a custom command to find an element by its text content.
// It is useful when you want to find an element that is broken up into
// multiple elements, but you still want to query for how the text is
// visible on the screen. For example, when a button that has an icon
// and a label, you cannot use `cy.findByText('label')` per say.
Cypress.Commands.add('findByTextContent', (text, ...rest) => {
  const hasText = typeof text === "string"
    ? (node) => node.textContent === text
    : (node) => text.test(node.textContent);
  const matcher = (_content, node) => {
    if (!hasText(node)) {
      return false;
    }
    return Array.from(node?.children || []).every((child) => !hasText(child));
  };
  matcher.toString = () => `findByTextContent(${text})`;
  return cy.findByText(matcher, ...rest);
});

// Custom command to drop and reseed the database via `yarn db:restore`
Cypress.Commands.add('dropAndSeedDb', () => {
  cy.exec('yarn db:restore');
});
