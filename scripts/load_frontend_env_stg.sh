export VUE_APP_ENV=staging
export VUE_APP_SERVER_DOMAIN=$(gcloud secrets versions access latest --secret="STG_BACKEND_API_DOMAIN")
