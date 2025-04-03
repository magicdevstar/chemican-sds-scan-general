#!/bin/bash
set -e
if [ -f .env ]; then
  source .env
fi

echo -e "Retrieving service account from Google Secret Manager for local development..."

# See if gcloud is installed
if ! command -v gcloud &> /dev/null; then
  echo -e "\033[0;33mNot logged in to Google Cloud. Firebase service account json file will not be saved! Please install and login to gcloud or save the file manually!\033[0m"
  exit 1
else
  # Save firebase service account json file
  mkdir -p ./backend/app/serviceAccount
  # For dev purposes, we can use the same service account for both firebase and google cloud logging
  echo "$(gcloud secrets versions access latest --secret='DEV_SERVICE_ACCOUNT_FIREBASE')" > "./backend/app/serviceAccount/firebase-dev.json"
  echo "$(gcloud secrets versions access latest --secret='DEV_SERVICE_ACCOUNT_GENERAL_SERVER')" > "./backend/app/serviceAccount/dev.json"
  echo "Saved firebase service account json file at ./backend/app/serviceAccount/firebase-dev.json and ./backend/app/serviceAccount/dev.json"
fi

# Extract the backend secret value from Secret Manager and save it to .dev.shared.env
SECRET_VALUE=$(gcloud secrets versions access latest --secret="DEV_ENV_FILE_GENERAL_SERVER")
echo "$SECRET_VALUE" > backend/app/.dev.shared.env
echo -e "\033[0;32mSaved backend secret value to backend/app/.dev.shared.env\033[0m"

# Use the e2e/frontend.env for now
# TODO: Decide on how to distribute frontend envs and replace this with a better solution
cp e2e/frontend.env frontend/.dev.shared.env
echo -e "\033[0;32mUpdated VUE_APP_ENV in frontend/.dev.shared.env to development\033[0m"

# Overwrite e2e/.env with Clerk Dev secrets
echo "$(gcloud secrets versions access latest --secret='DEV_CLERK_SECRET_KEY')" > e2e/.env
echo "$(gcloud secrets versions access latest --secret='DEV_CLERK_PUBLISHABLE_KEY')" >> e2e/.env
echo "$(gcloud secrets versions access latest --secret='DEV_CLERK_TESTING_TOKEN')" >> e2e/.env
