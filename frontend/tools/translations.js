const fs = require('fs');
const axios = require('axios');
const path = require('path');

const ignoreDuplicates = process.argv.includes('--ignore-duplicates');
const forceTranslate = process.argv.includes('--force-translate');

const openaiApiKey = process.env.OPENAI_API_KEY || process.env.OPEN_AI_API_KEY;
if (!openaiApiKey) {
  if (forceTranslate) {
    console.error(
      '\x1b[31m%s\x1b[0m',
      'No API key provided for OpenAI ($OPENAI_API_KEY) to do message translation. Translation is mandatory when using --force-translate.'
    );
    process.exit(1);
  }
  console.warn(
    '\x1b[33m%s\x1b[0m',
    '[WARN] No API key provided for OpenAI ($OPENAI_API_KEY). Skipping automatic translation and using empty string instead.'
  );
  console.warn(
    '\x1b[33m%s\x1b[0m',
    '[WARN] OpenAI ($OPENAI_API_KEY) に対するAPIキーが提供されていません。自動翻訳をスキップし、代わりに空の文字列を使用します。'
  );
}

const gatherMessages = async (
  messageFolder = './node_modules/.messages',
  outputFolder = './src/locales',
  defaultLocale = 'ja-JP',
  otherLocales = ['en-US']
) => {
  // Ensure the message folder exists
  if (!fs.existsSync(messageFolder)) {
    console.error(
      `\x1b[31m[ERROR] Message folder "${messageFolder}" does not exist. Please run \`npm run build:prod\` or \`npm run serve\` first.\x1b[0m`
    );
    return;
  }
  const combinedMessages = {};

  // Read each file in the message folder
  fs.readdirSync(messageFolder).forEach((file) => {
    const filePath = path.join(messageFolder, file);

    // Only process JSON files
    if (path.extname(file) === '.json') {
      const fileContent = fs.readFileSync(filePath, 'utf8');
      const messages = JSON.parse(fileContent);

      // Merge file contents into the combined messages
      Object.assign(combinedMessages, messages);
    }
  });

  // Sort combined messages by key
  const sortedMessages = Object.keys(combinedMessages)
    .sort()
    .reduce((acc, key) => {
      acc[key] = combinedMessages[key];
      return acc;
    }, {});

  // Warn about duplicate messages values
  const duplicateMessages = Object.entries(sortedMessages).filter(
    ([key, value]) =>
      Object.values(sortedMessages).filter((v) => v === value).length > 1
  );

  if (duplicateMessages.length > 0) {
    console.warn(
      '\x1b[33m%s\x1b[0m',
      `Duplicate messages found:\n${duplicateMessages
        .sort((a, b) => a[1].localeCompare(b[1]))
        .map(([key, value]) => `${key} (${value})`)
        .join('\n')}\n`
    );

    if (!ignoreDuplicates) {
      // Return with error code if duplicates are found
      console.error(
        '\x1b[31m%s\x1b[0m',
        'ERROR: Please move duplicates to lib/shared-messages.ts and use them from there.'
      );
      process.exit(1);
    }

    console.warn(
      '\x1b[33m%s\x1b[0m',
      'WARNING: Please use lib/shared-messages.ts to define messages that are used in multiple places.'
    );
  }

  // Write the combined messages to the default locale file
  const defaultLocaleFile = path.join(outputFolder, `${defaultLocale}.json`);
  const defaultLocaleContent = JSON.stringify(sortedMessages, null, 2) + '\n';
  if (
    !fs.existsSync(defaultLocaleFile) ||
    fs.readFileSync(defaultLocaleFile, 'utf8') !== defaultLocaleContent
  ) {
    fs.writeFileSync(defaultLocaleFile, defaultLocaleContent);
    console.log(`Messages combined and written to "${defaultLocaleFile}"`);
  }

  // Write empty messages for other locales
  for (const locale of otherLocales) {
    const localeFile = path.join(outputFolder, `${locale}.json`);
    let existingMessages = {};
    if (fs.existsSync(localeFile)) {
      const existingContent = fs.readFileSync(localeFile, 'utf8');
      existingMessages = JSON.parse(existingContent);
    }

    const contextDescription =
      'The application is a web application that allows users to scan and analyze SDS (Safety Data Sheets) for the chemical industry. The application provides an interface for uploading and analyzing SDS documents, extracting relevant information, and generating reports. The application also includes features for searching and filtering SDS documents, viewing chemical properties, and managing user accounts. Keep the voice and tone concise and professional and do not use end-of-sentence punctuation unless the message consists of multiple sentences.';

    const mergedMessages = await Promise.all(
      Object.keys(sortedMessages).map(async (key, index) => {
        if (existingMessages[key]) {
          return { [key]: existingMessages[key] };
        } else {
          // Extract the 5 messages preceding and following the current message alphabetically
          const messageKeys = Object.keys(sortedMessages);
          const contextMessageKeys = messageKeys.slice(
            Math.max(0, index - 5),
            Math.min(messageKeys.length, index + 6)
          );
          const messageContext = JSON.stringify(
            contextMessageKeys.reduce((acc, key) => {
              if (existingMessages[key]) {
                acc[key] = existingMessages[key];
              }
              return acc;
            }, {}),
            null,
            2
          );
          const context = `Context: ${contextDescription}\n\nExample translations:\n${messageContext}`;

          const translatedMessage = await translateMessage(
            defaultLocale,
            locale,
            sortedMessages[key],
            context
          );
          return { [key]: translatedMessage };
        }
      })
    ).then((results) => results.reduce((acc, obj) => ({ ...acc, ...obj }), {}));

    const mergedContent = JSON.stringify(mergedMessages, null, 2) + '\n';
    if (fs.readFileSync(localeFile, 'utf8') !== mergedContent) {
      fs.writeFileSync(localeFile, mergedContent);
      console.log(
        `\x1b[32m[RESULT] Updated messages written to "${localeFile}"\x1b[0m`
      );
    }
  }
};

async function translateMessage(
  sourceLocale,
  targetLocale,
  message,
  context = ''
) {
  if (!openaiApiKey) {
    return '';
  }
  // Use OpenAI's ChatGPT for translation
  try {
    const response = await axios.post(
      'https://api.openai.com/v1/chat/completions',
      {
        model: 'gpt-4o',
        messages: [
          {
            role: 'system',
            content: `Translate the following message from ${sourceLocale} to ${targetLocale}.\nContext: ${context}\n\nImportant: For the procedure to work, reply ONLY with the translated message, without any quotes or additional text.`,
          },
          {
            role: 'user',
            content: message,
          },
        ],
      },
      {
        headers: {
          Authorization: `Bearer ${openaiApiKey}`,
          'Content-Type': 'application/json',
        },
      }
    );
    console.info(
      `\x1b[94m[INFO] Translated message: "${message}" -> "${response.data.choices[0].message.content.trim()}" using ChatGPT.\x1b[0m`
    );
    return response.data.choices[0].message.content.trim();
  } catch (error) {
    console.error(
      '\x1b[31m%s\x1b[0m',
      '[ERROR] Error using OpenAI API:',
      error.response.data
    );
    throw error;
  }
}

gatherMessages();
