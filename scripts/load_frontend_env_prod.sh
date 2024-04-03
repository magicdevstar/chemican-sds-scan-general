export VUE_APP_ENV=production
export VUE_APP_SERVER_DOMAIN=$(gcloud secrets versions access latest --secret="PROD_BACKEND_API_DOMAIN")
