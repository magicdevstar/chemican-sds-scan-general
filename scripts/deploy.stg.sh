#!/bin/bash

set -e

# 現在のブランチ名を取得して保存
original_branch=$(git rev-parse --abbrev-ref HEAD)

# ブランチ名をユーザーから入力
read -p "デプロイ先のステージングブランチ名を入力してください (staging1, staging2, staging3): " branch_name

# 入力されたブランチ名が有効かどうかを確認
if [ "$branch_name" = "staging1" ] || [ "$branch_name" = "staging2" ] || [ "$branch_name" = "staging3" ]; then
  echo "フロントエンドを $branch_name ブランチにデプロイしています..."
  revision=$(date +"%Y%m%d%I%M%S")
  # 新しいブランチを作成し、切り替え
  git checkout -b "$branch_name"
  git add .
  git commit -m "Staging Deployment - $revision"
  git push -f origin "$branch_name"

  # デプロイが完了したら元のブランチに戻る
  git checkout "$original_branch"
else
  echo "無効なブランチ名です。staging1, staging2, staging3 のいずれかを指定してください。"
  exit 1
fi
