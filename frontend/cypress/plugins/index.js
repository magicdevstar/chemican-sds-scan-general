/// <reference types="cypress" />
const { startDevServer } = require('@cypress/webpack-dev-server')
const webpackConfig = require('@vue/cli-service/webpack.config')

/**
 * @type Cypress.PluginConfig
 */
module.exports = (on, config) => {
  on('dev-server:start', (options) => {

    // omit PWA Plugin during testing

    const modifiedWebpackConfig = {
      ...webpackConfig,
      plugins: (webpackConfig.plugins || []).filter((x) => {
        return x.constructor.name !== 'HtmlPwaPlugin'
      }),
    }

    return startDevServer({
      options,
      webpackConfig: modifiedWebpackConfig,
    })
  })

  return config
}