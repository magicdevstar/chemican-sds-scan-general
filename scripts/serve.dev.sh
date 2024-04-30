#!/bin/bash

echo "Project IDを設定しています..."
# 現在認証されているアカウントを取得
account=$(gcloud auth list --format="value(account)" --filter=status:ACTIVE)

if [ -z "$account" ]; then
  # 環境変数の取得のためにGoogle Cloudにログインする
  gcloud auth login
fi
gcloud config set project sds-scan
# 環境変数の読み込み
echo "環境変数を読み込んでいます..."
source scripts/load_frontend_env.sh
source scripts/load_frontend_env_dev.sh
cd frontend
# npm run serve
npm run serve