#!/bin/bash
export ENV="stg"
export ORIGIN_URL=$(gcloud secrets versions access latest --secret="STG_ORIGIN_URL")
export API_SERVER_HOST=$(gcloud secrets versions access latest --secret="STG_API_SERVER_HOST")
export BACKEND_CORS_ORIGINS=$(gcloud secrets versions access latest --secret="STG_BACKEND_CORS_ORIGINS")

export DEFAULT_MODULE_NAME=main
export MODULE_NAME=${MODULE_NAME:-$DEFAULT_MODULE_NAME}
export VARIABLE_NAME=${VARIABLE_NAME:-app}
export APP_MODULE=${APP_MODULE:-"$MODULE_NAME:$VARIABLE_NAME"}

export SECRET_KEY=$(gcloud secrets versions access latest --secret="STG_SECRET_KEY")
export FIRST_SUPERUSER=$(gcloud secrets versions access latest --secret="STG_FIRST_SUPERUSER")
export FIRST_SUPERUSER_PASSWORD=$(gcloud secrets versions access latest --secret="STG_FIRST_SUPERUSER_PASSWORD")
export FIRST_SUPERUSER_COMPANY_UUID=$(gcloud secrets versions access latest --secret="STG_FIRST_SUPERUSER_COMPANY_UUID")

export SDS_SCAN_DB_DIALECT=$(gcloud secrets versions access latest --secret="SDS_SCAN_DB_DIALECT")
export SDS_SCAN_DB_HOST=$(gcloud secrets versions access latest --secret="SDS_SCAN_DB_HOST")
export SDS_SCAN_DB_PORT=$(($(gcloud secrets versions access latest --secret="SDS_SCAN_DB_PORT")))
export SDS_SCAN_DB_DATABASE=$(gcloud secrets versions access latest --secret="STG_SDS_SCAN_DB_DATABASE")
export SDS_SCAN_DB_USER_NAME=$(gcloud secrets versions access latest --secret="SDS_SCAN_DB_USER_NAME")
export SDS_SCAN_DB_CHRSET_TYPE=
export SDS_SCAN_DB_PASSWORD=$(gcloud secrets versions access latest --secret="SDS_SCAN_DB_PASSWORD")
export SDS_SCAN_DB_SOCKET_DIR=$(gcloud secrets versions access latest --secret="SDS_SCAN_DB_SOCKET_DIR")
export SDS_SCAN_DB_CONNECTION_NAME=$(gcloud secrets versions access latest --secret="STG_SDS_SCAN_DB_CONNECTION_NAME")
export SDS_SCAN_DB_DRIVER_NAME=$(gcloud secrets versions access latest --secret="SDS_SCAN_DB_DRIVER_NAME")

export SDS_GOLANG_API=$(gcloud secrets versions access latest --secret="SDS_GOLANG_API_STG")
export SDS_EXPORT_CREATE_SIMPLE_API=$(gcloud secrets versions access latest --secret="SDS_EXPORT_CREATE_SIMPLE_API_STG")

if [ -z "$GOOGLE_APPLICATION_CREDENTIALS" ]; then
  export GOOGLE_APPLICATION_CREDENTIALS="serviceAccount/stg.json"
fi
export GOOGLE_STORAGE_BUCKET=$(gcloud secrets versions access latest --secret="STG_GOOGLE_STORAGE_BUCKET")
export GOOGLE_STORAGE_BUCKET_SDS_ATTACHMENT=$(gcloud secrets versions access latest --secret="STG_GOOGLE_STORAGE_BUCKET_SDS_ATTACHMENT")
export GOOGLE_STORAGE_BUCKET_BULK_PDF_DOWNLOAD=$(gcloud secrets versions access latest --secret="STG_GOOGLE_STORAGE_BUCKET_BULK_PDF_DOWNLOAD")

export SENDGRID_API_KEY=$(gcloud secrets versions access latest --secret="TEST_SENDGRID_API_KEY")
export STRIPE_SECRET_KEY=$(gcloud secrets versions access latest --secret="STRIPE_SECRET_KEY")

export SLACK_WEBHOOK_URL_SDS=$(gcloud secrets versions access latest --secret="SLACK_WEBHOOK_URL_LOG")
export SLACK_WEBHOOK_URL_REGISTRATION=$(gcloud secrets versions access latest --secret="SLACK_WEBHOOK_URL_LOG")
export SLACK_WEBHOOK_URL_PLAN=$(gcloud secrets versions access latest --secret="SLACK_WEBHOOK_URL_LOG")
export SLACK_WEBHOOK_URL_LOG=$(gcloud secrets versions access latest --secret="SLACK_WEBHOOK_URL_LOG")
export SLACK_WEBHOOK_URL_INQUIRY=$(gcloud secrets versions access latest --secret="SLACK_WEBHOOK_URL_LOG")
export SLACK_WEBHOOK_URL_GENERAL_CHANNEL=$(gcloud secrets versions access latest --secret="SLACK_WEBHOOK_URL_LOG")
export SLACK_WEBHOOK_URL_DYNAMIC_LIST=$(gcloud secrets versions access latest --secret="SLACK_WEBHOOK_URL_LOG")

export AWS_SES_REGION=$(gcloud secrets versions access latest --secret="AWS_SES_REGION")
export AWS_SES_ACCESS_KEY=$(gcloud secrets versions access latest --secret="AWS_SES_ACCESS_KEY")
export AWS_SES_SECRET_KEY=$(gcloud secrets versions access latest --secret="AWS_SES_SECRET_KEY")

export HUBSPOT_TOKEN=$(gcloud secrets versions access latest --secret="STG_HUBSPOT_TOKEN")
export HUBSPOT_COMPANY_ID=$(gcloud secrets versions access latest --secret="STG_HUBSPOT_COMPANY_ID")

export EMAILS_FROM_EMAIL="info.stg@sdsocr.com"
export EMAILS_FROM_NAME="Chemican(staging)"

export CLOUD_TASKS_DYNAMIC_LIST_QUEUE=$(gcloud secrets versions access latest --secret="STG_CLOUD_TASKS_DYNAMIC_LIST_QUEUE")
export BOT_USER_UUID=$(gcloud secrets versions access latest --secret="STG_BOT_USER_UUID")
export CHECKLIST_ADMIN_USER_UUID=$(gcloud secrets versions access latest --secret="STG_CHECKLIST_ADMIN_USER_UUID")

if [ -z "$FIREBASE_CREDENTIALS" ]; then
  export FIREBASE_CREDENTIALS="serviceAccount/firebase-stg.json"
fi

export ZENDESK_SUBDOMAIN=$(gcloud secrets versions access latest --secret="ZENDESK_SUBDOMAIN")
export ZENDESK_API_TOKEN=$(gcloud secrets versions access latest --secret="STG_ZENDESK_API_TOKEN")
export ZENDESK_EMAIL=$(gcloud secrets versions access latest --secret="ZENDESK_EMAIL")
export EMAIL_RECIPIENTS=$(gcloud secrets versions access latest --secret="STG_ZENDESK_EMAIL_RECIPIENTS")

export ASANA_ACCESS_TOKEN=$(gcloud secrets versions access latest --secret="ASANA_ACCESS_TOKEN")
export ASANA_CHECKLIST_PROJECT_ID=$(gcloud secrets versions access latest --secret="ASANA_CHECKLIST_PROJECT_ID")

export ACCESS_LOG_PUBSUB_TOPIC_ID=$(gcloud secrets versions access latest --secret="STG_GENERAL_ACCESS_LOG_PUBSUB_TOPIC_ID")

export DOCUMENT_REQUEST_URL=$(gcloud secrets versions access latest --secret="DOCUMENT_REQUEST_URL")