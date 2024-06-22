module.exports = {
  extends: [
    'eslint:recommended',
    'plugin:@typescript-eslint/recommended',
    'plugin:vue/recommended',
    'prettier',
  ],
  parser: 'vue-eslint-parser',
  parserOptions: {
    parser: '@typescript-eslint/parser',
    sourceType: 'module',
    project: './tsconfig.json',
    extraFileExtensions: ['.vue']
  },
  plugins: ['vue'],
  rules: {
    semi: ['error', 'always'],
    quotes: ['error', 'single'],
    "comma-dangle": ["error", "only-multiline"],
    "@typescript-eslint/ban-ts-ignore": 'off',
    "@typescript-eslint/no-non-null-assertion": 'error',
    "@typescript-eslint/consistent-type-assertions": 'error'
  },
  overrides: [
    {
      files: ['*.ts', '*.tsx'],
      rules: {
        '@typescript-eslint/ban-ts-comment': 'off',
        'no-useless-escape': 'off'
      },
    },
  ],
  ignorePatterns: ['.eslintrc.*', 'babel.config.*', 'vue.config.*'],
};
