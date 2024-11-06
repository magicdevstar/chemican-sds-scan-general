const webpack = require('webpack');
const path = require('path');
const { dependencies } = require('./package.json');

module.exports = {
  entry: {
    vendor: [
      ...Object.keys(dependencies),
      'vuetify/lib/components',
      'vuetify/dist/vuetify.min.css',
      'pdfjs-dist/legacy/build/pdf',
    ],
  },
  module: {
    rules: [
      {
        test: /\.vue$/,
        loader: 'vue-loader',
      },
      {
        test: /\.m?js$/,
        exclude: /node_modules\/(?!pdfjs-dist)/, // pdfjs-distと@pdftron/pdfjs-express-viewerを除外しないように更新
        use: {
          loader: 'babel-loader',
        },
      },
      {
        test: /\.css$/,
        use: ['style-loader', 'css-loader'],
      },
      {
        test: /\.s[ac]ss$/i,
        use: ['style-loader', 'css-loader', 'sass-loader'],
      },
    ],
  },
  output: {
    path: path.join(__dirname, 'dist/dll'),
    filename: '[name].dll.js',
    library: '[name]_lib',
  },
  plugins: [
    new webpack.DllPlugin({
      path: path.join(__dirname, '[name]-manifest.json'),
      name: '[name]_lib',
    }),
  ],
};
