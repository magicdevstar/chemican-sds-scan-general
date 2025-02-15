#!/bin/bash
# netlify login でログインしてください
set -e

# Netlify CLIがインストールされているか確認
if ! command -v netlify &> /dev/null
then
    echo "Netlify CLI がインストールされていません。"
    echo "npm install -g netlify-cli でインストールしてください。"
    exit 1
fi

# NetlifyサイトIDを変数に保持
SITE_ID="5a868a61-59f0-415f-8f2c-7797c2a570be"

# Netlifyサイトとリンク
netlify link --id $SITE_ID

# 現在のブランチを取得
current_branch=$(git branch --show-current)

echo "現在のブランチをNetlifyにデプロイしています..."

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
source scripts/load_frontend_env_stg.sh
# ビルド前にdistのクリア
echo "フロントエンドをビルドしています..."

cd frontend

if [ -d "dist" ]; then
rm -rf dist
fi
mkdir dist
chmod +x dist

# ビルドコマンドを実行
npm run build:stg

# Netlifyにデプロイ
netlify deploy --dir=dist --branch=$current_branch --prod

echo "デプロイが成功しました。"

# バックエンドのデプロイ
./scripts/deploy.backend.sh stg
