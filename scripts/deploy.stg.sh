#!/bin/bash

set -e

# ブランチ名をユーザーから入力
read -p "デプロイ先のステージングブランチ名を入力してください (staging1, staging2, staging3): " branch_name

# 入力されたブランチ名が有効かどうかを確認
if [ "$branch_name" = "staging1" ] || [ "$branch_name" = "staging2" ] || [ "$branch_name" = "staging3" ]; then
  echo "フロントエンドを $branch_name ブランチにデプロイしています..."
  revision=$(date +"%Y%m%d%I%M%S")
  
  # 強制的にリモートブランチにプッシュ
  git push -f origin "$branch_name"
  
  # プッシュが成功したかを確認
  if [ $? -eq 0 ]; then
    echo "デプロイが成功しました。"
  else
    echo "デプロイが失敗しました。"
  fi
else
  echo "無効なブランチ名です。staging1, staging2, staging3 のいずれかを指定してください。"
  exit 1
fi
