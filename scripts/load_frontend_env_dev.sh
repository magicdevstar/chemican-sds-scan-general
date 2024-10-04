export VUE_APP_ENV=development
export VUE_APP_BACKEND_API_URL=$(gcloud secrets versions access latest --secret="DEV_BACKEND_API_URL")
