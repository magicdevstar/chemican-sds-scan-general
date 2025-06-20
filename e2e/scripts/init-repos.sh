#!/bin/bash
set -e
if [ -f .env ]; then
  source .env
fi

# See if gcloud is installed
if ! command -v gcloud &> /dev/null; then
  echo -e "\e[33mNot logged in to Google Cloud. Firebase service account json file will not be saved! Please install and login to gcloud or save the file manually!\e[0m"
else
  # Save firebase service account json file
  mkdir -p ../${BACKEND_CONTEXT:-.}/backend/app/serviceAccount
  echo "$(gcloud secrets versions access latest --secret='DEV_SERVICE_ACCOUNT_FIREBASE')" > "../${BACKEND_CONTEXT:-.}/backend/app/serviceAccount/firebase-dev.json"
  echo "Saved firebase service account json file at ${BACKEND_CONTEXT:-.}/backend/app/serviceAccount/firebase-dev.json"
fi
