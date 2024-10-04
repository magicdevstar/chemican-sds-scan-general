export VUE_APP_ENV=production
export VUE_APP_BACKEND_API_URL=$(gcloud secrets versions access latest --secret="PROD_BACKEND_API_URL")
