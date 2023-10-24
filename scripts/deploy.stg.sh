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

echo "現在のブランチ（$current_branch）をNetlifyにデプロイしています..."

cd frontend
# ビルドコマンドを実行
npm run build:stg

# Netlifyにデプロイ
netlify deploy --dir=dist --branch=$current_branch --prod

echo "デプロイが成功しました。"