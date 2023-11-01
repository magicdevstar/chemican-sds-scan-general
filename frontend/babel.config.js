module.exports = {
  presets: [
    '@babel/preset-env',
    [
      '@vue/cli-plugin-babel/preset',
      {
        useBuiltIns: 'entry',
      },
    ],
  ],
  plugins: ['@babel/plugin-proposal-optional-chaining'],
};
