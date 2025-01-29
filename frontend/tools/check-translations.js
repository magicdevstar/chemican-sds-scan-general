const fs = require('fs');
const path = require('path');

// Configuration
const LOCALES_FILE_PATH = path.resolve(__dirname, '../src/locales/ja-JP.json');
const SOURCE_FOLDER = path.resolve(__dirname, '../src');
const TS_CONFIG_PATH = path.resolve(__dirname, '../tsconfig.json');

const { execSync } = require('child_process');

function getImportedFiles(entryFile) {
  try {
    const command = `npx dependency-tree --directory=${SOURCE_FOLDER} ${entryFile} --list-form -t ${TS_CONFIG_PATH}`;
    const output = execSync(command).toString();
    return output
      .split('\n')
      .filter((file) => !file.includes('node_modules') && file !== '');
  } catch (error) {
    console.error(`Error processing file ${entryFile}: ${error}`);
    return [];
  }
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

    // Collect keys from the variable that defineMessages() is assigned to
    const variable = match[1];

    // Search for keys that the variable is used with
    const variableKeyRegex = new RegExp(`(?<!\\w)${variable}\\.(\\w+)`, 'g');

    // Using the regex, find all the keys that are used with the variable
    while ((subMatch = variableKeyRegex.exec(fileContent)) !== null) {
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
async function checkLocales() {
  let failed = false;
  // Read the defined locales
  const definedLocales = JSON.parse(
    fs.readFileSync(LOCALES_FILE_PATH, 'utf-8')
  );
  const definedKeys = new Set(Object.keys(definedLocales));

  // Start from the entry point and traverse imports
  const entryPoint = path.resolve(SOURCE_FOLDER, 'main.ts');
  const sourceFiles = await getImportedFiles(entryPoint);
  const missingKeys = new Set();
  const consumedKeys = new Set();

  sourceFiles.forEach((file) => {
    const content = fs.readFileSync(file, 'utf-8');

    // Extract keys from defineMessages
    const defineMessagesKeys = extractDefineMessagesKeys(content, file);
    defineMessagesKeys.forEach((key) => {
      if (!definedKeys.has(key)) {
        missingKeys.add([key, file]);
      } else {
        consumedKeys.add(key);
      }
    });

    // Extract keys from sharedMessages
    const sharedMessagesKeys = extractSharedMessagesKeys(content);
    // If there are sharedMessages keys, make sure that there is an
    // import statement for sharedMessages
    if (sharedMessagesKeys.length > 0) {
      const sharedMessagesImportRegex =
        /import sharedMessages from '@\/lib\/shared-messages';/g;
      if (!sharedMessagesImportRegex.test(content)) {
        console.error(
          `File ${path.relative(
            SOURCE_FOLDER,
            file
          )} has sharedMessages keys but no (correct) import statement for sharedMessages.\n`
        );
        failed = true;
      }
    }
    sharedMessagesKeys.forEach((key) => {
      if (!definedKeys.has(key)) {
        missingKeys.add([key, file]);
      } else {
        consumedKeys.add(key);
      }
    });
  });

  // Check for unused keys
  const unusedKeys = new Set();
  definedKeys.forEach((key) => {
    if (!consumedKeys.has(key)) {
      unusedKeys.add(key);
    }
  });

  // Report number of files checked
  console.info(`Checked ${sourceFiles.length} files.`);

  // Report number of keys
  console.info(`Defined keys: ${definedKeys.size}`);

  // Report unused keys
  if (unusedKeys.size > 0) {
    failed = true;
    console.error('\x1b[33m\nUnused Keys:\x1b[0m');
    unusedKeys.forEach((key) => {
      console.warn(`\x1b[33m  - ${key}\x1b[0m`);
    });
    console.log();
  } else {
    console.log('\x1b[32mNo unused keys found!\x1b[0m');
  }

  // Report missing keys
  if (missingKeys.size > 0) {
    failed = true;
    console.error('\x1b[31m\nMissing Keys:\x1b[0m');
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
    for (const file in missingKeysByFile) {
      console.warn(`\x1b[31m\n${file}:\x1b[0m`);
      missingKeysByFile[file].forEach((key) => {
        console.warn(`\x1b[31m  - ${key}\x1b[0m`);
      });
    }
    // Print distinct missing keys using Set
    console.warn('\x1b[31m\nDistinct missing keys:\x1b[0m');
    const distinctMissingKeys = new Set();
    missingKeys.forEach(([key]) => {
      distinctMissingKeys.add(key);
    });
    distinctMissingKeys.forEach((key) => {
      console.warn(`\x1b[31m  - ${key}\x1b[0m`);
    });
    console.log();
  } else {
    console.log('\x1b[32mNo missing keys found!\x1b[0m');
  }

  // Set exit code based on whether there are any issues
  process.exit(failed ? 1 : 0);
}

// Execute the check
checkLocales();
