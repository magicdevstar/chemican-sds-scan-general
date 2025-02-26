#!/bin/bash

if [ "$1" = "prod" ]; then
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
  source scripts/load_frontend_env_prod.sh
  # ビルド前にdistのクリア
  echo "フロントエンドをビルドしています..."
  cd frontend
  if [ -d "dist" ]; then
    rm -rf dist
  fi
  mkdir dist
  chmod +x dist

  # ビルド&デプロイ
  export NODE_OPTIONS=--openssl-legacy-provider

  # NODE_OPTIONSの設定が受け入れられるかどうかをチェック
  node -e "" &> /dev/null
  if [ $? -ne 0 ]; then
    echo "Error: Invalid NODE_OPTIONS"
    echo "Node.jsのバージョンが間違っている可能性があります。"
    echo "nvm use v18.14.0を実行してみてください。"
    exit 1
  fi

  set -e
  # 現在のOSを取得
  os=$(uname)
  # 本番環境へのデプロイ
  if [ "$1" = "prod" ]; then
    npm run build:prod
    
    echo "フロントエンドを本番環境へデプロイしています..."
    revision=`date +"%Y%m%d%I%M%S"`
    # OSによってsedコマンドを出し分け
    if [ "$os" = "Darwin" ]; then
      # macOS (Darwin) の場合
      sed -E -i '' "s/g_revision *= *'0'/g_revision='$revision'/g" ./dist/index.html
    else
      # それ以外（主にLinux）の場合
      sed -E -i "s/g_revision *= *'0'/g_revision='$revision'/g" ./dist/index.html
    fi
    echo "{\"revision\": \"$revision\"}" > ./dist/revision.json
    
    firebase deploy --project=sds-ocr --only hosting:sds-ocr
    echo "フロントエンドが本番環境へデプロイされました"
  fi
  cd ../
if [ "$1" = "stg" ]; then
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

  echo "デプロイがStaging環境にデプロイされました。"
else
  echo "第一引数にはprodを指定してください"
  exit 1
fi