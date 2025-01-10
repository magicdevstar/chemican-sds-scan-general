const fs = require('fs');
const path = require('path');

// Configuration
const LOCALES_FILE_PATH = path.resolve(__dirname, '../src/locales/ja-JP.json');
const SOURCE_FOLDER = path.resolve(__dirname, '../src');

// Helper: Recursively read files in a directory
function getFiles(dir, ext = []) {
  let results = [];
  fs.readdirSync(dir).forEach((file) => {
    const filePath = path.resolve(dir, file);
    const stat = fs.statSync(filePath);

    if (stat && stat.isDirectory()) {
      results = results.concat(getFiles(filePath, ext));
    } else if (ext.some((e) => filePath.endsWith(e))) {
      results.push(filePath);
    }
  });
  return results;
}

// Helper: Extract messages from defineMessages
function extractDefineMessagesKeys(fileContent, filePath) {
  const defineMessagesRegex =
    /const\s+(\w+)\s*=\s*defineMessages\(\{([\s\S]*?)\}\)/g;
  const messageKeyRegex = /(\w+)\s*:\s*{\s*id:\s*['"]([\w.-]+)['"]/g;
  const keys = [];
  let match;

  while ((match = defineMessagesRegex.exec(fileContent)) !== null) {
    const objectContent = match[2];

    let subMatch;
    while ((subMatch = messageKeyRegex.exec(objectContent)) !== null) {
      const key = subMatch[1];
      const messageId = `${path
        .relative(SOURCE_FOLDER, filePath)
        .replace(/\.[^/.]+$/, '')
        .replace(/[\/\\]/g, '.')}.${key}`;
      keys.push(messageId);
    }
  }
  return keys;
}

// Helper: Extract sharedMessages keys
function extractSharedMessagesKeys(fileContent) {
  const sharedMessagesRegex = /sharedMessages\.([\w-]+)/g;
  const keys = [];
  let match;

  while ((match = sharedMessagesRegex.exec(fileContent)) !== null) {
    keys.push(`lib.shared-messages.${match[1]}`);
  }

  return keys;
}

// Main function
function checkLocales() {
  // Read the defined locales
  const definedLocales = JSON.parse(
    fs.readFileSync(LOCALES_FILE_PATH, 'utf-8')
  );
  const definedKeys = new Set(Object.keys(definedLocales));

  // Crawl source files
  const sourceFiles = getFiles(SOURCE_FOLDER, ['.ts', '.vue']);
  const missingKeys = new Set();

  sourceFiles.forEach((file) => {
    const content = fs.readFileSync(file, 'utf-8');

    // Extract keys from defineMessages
    const defineMessagesKeys = extractDefineMessagesKeys(content, file);
    defineMessagesKeys.forEach((key) => {
      if (!definedKeys.has(key)) {
        missingKeys.add([key, file]);
      }
    });

    // Extract keys from sharedMessages
    const sharedMessagesKeys = extractSharedMessagesKeys(content);
    sharedMessagesKeys.forEach((key) => {
      if (!definedKeys.has(key)) {
        missingKeys.add([key, file]);
      }
    });
  });

  // Report results
  if (missingKeys.size > 0) {
    console.log('\nMissing Keys:');
    // Aggregate by file
    const missingKeysByFile = {};
    missingKeys.forEach(([key, f]) => {
      const file = path.relative(SOURCE_FOLDER, f);
      if (!missingKeysByFile[file]) {
        missingKeysByFile[file] = [];
      }
      if (!missingKeysByFile[file].includes(key)) {
        missingKeysByFile[file].push(key);
      }
    });
    // Print
    for (const file in missingKeysByFile) {
      console.log(`\n${file}:`);
      missingKeysByFile[file].forEach((key) => {
        console.log(`  - ${key}`);
      });
    }

    // Print distinct missing keys using Set
    console.log('\nDistinct missing keys:');
    const distinctMissingKeys = new Set();
    missingKeys.forEach(([key]) => {
      distinctMissingKeys.add(key);
    });
    distinctMissingKeys.forEach((key) => {
      console.log(`  - ${key}`);
    });

    // Print files with issues
    console.log('\nFiles with issues:');
    const filesWithIssues = new Set();
    missingKeys.forEach(([, f]) => {
      filesWithIssues.add(f);
    });
    filesWithIssues.forEach((f) => {
      console.log(`${path.relative(SOURCE_FOLDER, f)}`);
    });
  } else {
    console.log('\nNo missing keys found!');
  }
}

// Execute the check
checkLocales();
