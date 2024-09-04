declare namespace NodeJS {
  interface ProcessEnv {
    readonly NODE_ENV: 'production' | 'development';
    readonly VUE_APP_ENV: 'production' | 'development';
    readonly VUE_APP_DOMAIN: string;
    readonly VUE_APP_DOMAIN_DEV: string;
    readonly VUE_APP_SERVER_DOMAIN: string;
    readonly VUE_APP_PDFJS_EXPRESS_VIEWER_API_KEY: string;
    readonly VUE_APP_SITE_KEY: string;
  }
}
