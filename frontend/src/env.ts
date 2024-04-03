export let apiUrl = `https://${process.env.VUE_APP_SERVER_DOMAIN}`;
if (process.env.VUE_APP_ENV == 'development') {
    apiUrl = `http://${process.env.VUE_APP_SERVER_DOMAIN}`;
}
export const appName = process.env.VUE_APP_NAME;
