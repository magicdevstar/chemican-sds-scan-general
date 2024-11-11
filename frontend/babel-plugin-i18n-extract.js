const fs = require('fs');
const path = require('path');

const globalMessageStore = {};

module.exports = function ({ types: t }) {
  return {
    pre(file) {
      // Add the file key to the global message store
      if (!globalMessageStore[file.opts.filename]) {
        globalMessageStore[file.opts.filename] = {};
      }
      foundDefineMessages = false;
    },
    visitor: {
      CallExpression(filePath, state) {
        const { opts } = state;
        const { idPathPrefixFolder = './src' } = opts;

        if (filePath.node.callee.name === 'defineMessages') {
          foundDefineMessages = true;
          const messages = {};
          filePath.node.arguments[0].properties.forEach((property) => {
            if (
              t.isObjectProperty(property) &&
              t.isStringLiteral(property.value)
            ) {
              const key = property.key.name || property.key.value;
              const message = property.value.value;

              // Generate the message ID based on the relative path to the specified folder
              const absoluteFilePath = state.file.opts.filename;
              const relativePath = path.relative(
                idPathPrefixFolder,
                absoluteFilePath
              );
              const messageId = `${relativePath
                .replace(/\.[^/.]+$/, '')
                .replace(/[\/\\]/g, '.')}.${key}`;

              // Collect the message for locale file output
              messages[messageId] = message;

              // Replace original message with the generated message ID
              property.value = t.stringLiteral(messageId);
            }
          });

          // Accumulate messages by file path for individual file output
          globalMessageStore[state.file.opts.filename] = messages;
        }
      },
    },
    post() {
      const { messageFolder = './node_modules/.messages' } = this.opts;

      // Ensure the message folder exists
      fs.mkdirSync(messageFolder, { recursive: true });

      // Write messages for each file into individual JSON files
      Object.keys(globalMessageStore).forEach((filePath) => {
        const messages = globalMessageStore[filePath];

        // Generate a file name based on the relative path of the source file
        const relativePath = path.relative(process.cwd(), filePath);
        const messageFilePath = path.resolve(
          messageFolder,
          `${relativePath.replace(/[\/\\]/g, '_')}.json`
        );

        if (Object.keys(messages).length === 0) {
          // If no messages, delete file if it exists
          if (fs.existsSync(messageFilePath)) {
            fs.unlinkSync(messageFilePath);
          }
        } else {
          // Sort messages alphabetically by key
          const sortedMessages = Object.keys(messages)
            .sort()
            .reduce((acc, key) => {
              acc[key] = messages[key];
              return acc;
            }, {});

          // Convert sorted messages to JSON string
          const newContent = JSON.stringify(sortedMessages, null, 2);

          // Write to the message file if content has changed or if the file does not exist
          if (
            !fs.existsSync(messageFilePath) ||
            fs.readFileSync(messageFilePath, 'utf8') !== newContent
          ) {
            fs.writeFileSync(messageFilePath, newContent);
          }
        }
      });
    },
  };
};
