const webpack = require('webpack');
const path = require('path');
const WebpackShellPlugin = require('webpack-shell-plugin');

module.exports = {
  configureWebpack: (config) => {
    if (
      process.env.NODE_ENV === 'production' ||
      process.env.NODE_ENV === 'staging'
    ) {
      config.optimization.minimizer[0].options.terserOptions = Object.assign(
        {},
        config.optimization.minimizer[0].options.terserOptions,
        {
          ecma: 5,
          compress: {
            keep_fnames: true,
          },
          warnings: false,
          mangle: {
            keep_fnames: true,
          },
        }
      );
    }
    config.module.rules.push({
      test: /\.m?js$/,
      exclude: /node_modules\/(?!pdfjs-dist)/, // pdfjs-distと@pdftron/pdfjs-express-viewerを除外しないように更新
      use: {
        loader: 'babel-loader',
      },
    });
    config.plugins.push(
      new webpack.DllReferencePlugin({
        context: path.resolve(__dirname),
        manifest: require('./vendor-manifest.json'),
      }),
      new WebpackShellPlugin({
        onBuildExit: ['npm run i18n:gather'],
      })
    );
  },
  chainWebpack: (config) => {
    config.module
      .rule('vue')
      .use('vue-loader')
      .loader('vue-loader')
      .tap((options) =>
        Object.assign(options, {
          transformAssetUrls: {
            'v-img': ['src', 'lazy-src'],
            'v-card': 'src',
            'v-card-media': 'src',
            'v-responsive': 'src',
          },
        })
      );

    // Add the babel-plugin-i18n-extract to the babel-loader,
    // making sure it's only applied for the `<script>` block.
    config.module
      .rule('ts')
      .use('babel-loader')
      .loader('babel-loader')
      .tap((options) => {
        // Ensure options and plugins are defined
        options = options || {};
        options.plugins = options.plugins || [];
        options.plugins.push('./babel-plugin-i18n-extract.js');
        return options;
      });
  },
  outputDir: 'dist',
};
