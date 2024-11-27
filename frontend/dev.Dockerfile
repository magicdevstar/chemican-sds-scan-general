# ベースイメージとして指定するNode.jsのバージョン
FROM node:18.14.0

# 作業ディレクトリの作成
WORKDIR /app

# package.jsonとpackage-lock.jsonをコピーして依存関係をインストール
COPY package*.json ./
COPY webpack.dll.config.js ./

# 依存関係のインストール
RUN npm install

# アプリケーションのソースコードを先にコピー
COPY . .

# build:dllを実行する
RUN npm run build:dll

# 開発サーバーを起動
CMD ["npm", "run", "serve"]

# ホストとコンテナの間でポートを開放
EXPOSE 8080