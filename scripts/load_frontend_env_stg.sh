export VUE_APP_ENV=staging
export VUE_APP_BACKEND_API_URL=$(gcloud secrets versions access latest --secret="STG_BACKEND_API_URL")
