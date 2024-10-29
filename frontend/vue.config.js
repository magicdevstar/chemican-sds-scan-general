const webpack = require('webpack');
const path = require('path');

module.exports = {
  // Fix Vuex-typescript in prod: https://github.com/istrib/vuex-typescript/issues/13#issuecomment-409869231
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
    config.stats = 'detailed';
    config.plugins.push(
      new webpack.DllReferencePlugin({
        context: path.resolve(__dirname),
        manifest: require('./vendor-manifest.json'),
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
  },
  outputDir: 'dist',
};
