#!/bin/bash
set -e

echo "Project IDを設定しています..."
# 現在認証されているアカウントを取得
account=$(gcloud auth list --format="value(account)" --filter=status:ACTIVE)

if [ -z "$account" ]; then
  # 環境変数の取得のためにGoogle Cloudにログインする
  gcloud auth login
fi
gcloud config set project sds-scan

# バックエンドのビルド
echo "backendをビルドしています..."
cd backend/app

if [ "$1" = "prod" ]; then
  gcloud builds submit --tag us-central1-docker.pkg.dev/sds-scan/cloud-run-source-deploy/prod-general-sds-ocr
  echo "backendを本番環境にデプロイしています"
  gcloud run deploy prod-general-sds-ocr --image=us-central1-docker.pkg.dev/sds-scan/cloud-run-source-deploy/prod-general-sds-ocr --region us-central1 --platform managed
  echo "backendが本番環境にデプロイされました"
  LATEST_REVISION=$(gcloud run services list --platform managed --region us-central1 --format="value(status.latestCreatedRevisionName)" --filter="metadata.name=prod-general-sds-ocr")
  gcloud run services update-traffic prod-general-sds-ocr --platform managed --region us-central1 --to-revisions=${LATEST_REVISION}=100
  echo "トラフィックを最新版のrevisionに向けました"
elif [ "$1" = "stg" ]; then
  gcloud builds submit --tag us-central1-docker.pkg.dev/sds-scan/cloud-run-source-deploy/stg-general-sds-ocr
  echo "backendをステージング環境にデプロイしています"
  gcloud run deploy stg-general-sds-ocr --image=us-central1-docker.pkg.dev/sds-scan/cloud-run-source-deploy/stg-general-sds-ocr --region us-central1 --platform managed
  echo "backendがステージング環境にデプロイされました"
  LATEST_REVISION=$(gcloud run services list --platform managed --region us-central1 --format="value(status.latestCreatedRevisionName)" --filter="metadata.name=stg-general-sds-ocr")
  gcloud run services update-traffic stg-general-sds-ocr --platform managed --region us-central1 --to-revisions=${LATEST_REVISION}=100
  echo "トラフィックを最新版のrevisionに向けました"
elif [ "$1" = "dev" ]; then
  gcloud builds submit --tag us-central1-docker.pkg.dev/sds-scan/cloud-run-source-deploy/dev-general-sds-ocr
  echo "backendをDEV環境にデプロイしています"
  gcloud run deploy dev-general-sds-ocr --image=us-central1-docker.pkg.dev/sds-scan/cloud-run-source-deploy/dev-general-sds-ocr --region us-central1 --platform managed
  echo "backendがDEV環境にデプロイされました"
  LATEST_REVISION=$(gcloud run services list --platform managed --region us-central1 --format="value(status.latestCreatedRevisionName)" --filter="metadata.name=dev-general-sds-ocr")
  gcloud run services update-traffic dev-general-sds-ocr --platform managed --region us-central1 --to-revisions=${LATEST_REVISION}=100
  echo "トラフィックを最新版のrevisionに向けました"
else
  echo "第一引数にはprodかstgかdevを指定してください"
fi

cd ../../
