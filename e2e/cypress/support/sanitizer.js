import '@testing-library/cypress/add-commands';
import 'cypress-iframe';

// Custom command to login to the application programmatically
Cypress.Commands.add('decodeEscapedCharacter', (text) => {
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
