# ケミカン

このリポジトリには、Chemican SDSスキャンアプリケーションのフロントエンド、バックエンド、およびE2Eテストのモノレポが含まれています。

---

## 開発手順

### Docker Composeを使用

#### 前提条件

- DockerとDocker Compose
- Cloud SDK の[インストール](https://cloud.google.com/sdk/docs/install?hl=JA)。インストール後は `gcloud`、`gsutil`、`bq` がコマンドライン上で使用可能になる
- `gcloud config set project sds-scan`を実行し、production 環境と接続できるようにする
- NPM (例: `brew install npm`でインストール

#### セットアップ

1. `npm run init` を実行して必要な依存関係をインストールし、環境を設定します。リポジトリをクローンした後は一度だけ実行する必要があります。
2. `docker-compose up database_init` を実行してデータベースを初期化します。これはリポジトリをクローンした後や、データベースをリセットしたいときに一度だけ実行する必要があります。
3. `docker-compose up general_frontend general_server`

これでバックエンドとフロントエンドのサービスが開始されます。バックエンドは `http://localhost:8000` で、フロントエンドは `http://localhost:8080` で利用可能です。`test@example.com` または `test+client@example.com` と `Test1!Test1!` をパスワードとしてログインできます。


## End-to-End テスト

E2E テストは、Cypress を使用しています。テストを実行するには、以下の手順に従ってください。

### Quickstart

1. `npm run init:e2e` を実行して必要な依存関係をインストールし、環境を設定します。### テストの実行
2. `npm run e2e docker up` を実行してDockerサービスを開始します。これには、実行ごとに新しいデータベースの初期化が含まれます。
3. `npm run e2e cy:open` を実行してインタラクティブモードでテストを実行するか、`npm run e2e cy:run` を実行してヘッドレスモードでテストを実行します

詳細情報と利用可能なすべてのコマンドについては、[E2E README](e2e/README.md) を参照してください。

### Pytestの実行

pytestsを実行する最も簡単な方法は、提供されたDocker Compose構成を使用することです。これにより、必要なサービスが開始され、コンテナ内でテストが実行されます。 `npm run init` で初期化された場合、pytestを実行するためのショートカットが提供されます。

1. `npm run pytest` or `docker compose -f docker-compose.yml -f docker-compose.pytest.yml up pytest`

---

## 関連リポジトリ

|役割|URL|ホスティングマシン|
|-|-|-|
|管理画面用サーバー|https://github.com/GoodMoneyger/sds_scan_admin_server|Cloud Run|
|管理画面用フロントエンド|https://github.com/GoodMoneyger/sds_scan_admin_frontend|Netlify|
|顧客画面用フロントエンド|https://github.com/GoodMoneyger/sds_scan_general|Cloud Run (backend), Netlify (frontend)|
|データベース管理|https://github.com/GoodMoneyger/sds_scan_database|Cloud SQL|
|エクスポート用サーバー|https://github.com/GoodMoneyger/sds_scan_export|Cloud Run|
|SDSからデータを抽出するAIサーバー|https://github.com/GoodMoneyger/sds_scan_pdf_analysis|Cloud Run Jobs|
|直近アップロードされたSDSをピックアップするサーバー|https://github.com/GoodMoneyger/sds_scan_pdf_analysis_handler|Cloud Run Jobs|
|大量アップロードをするサーバー|https://github.com/GoodMoneyger/sds_scan_bulk_pdf_upload|Cloud Run|
|LP|https://github.com/GoodMoneyger/chemican_lp|Netlify|

---

## ドキュメント

機能の一覧や進捗などは[Github](https://github.com/orgs/GoodMoneyger/projects)で管理

---

## ディレクトリ構造

| ディレクトリ | 備考                                           |
| ------------ | ---------------------------------------------- |
| /backend     | python: FastAPI を使ったサーバーのディレクトリ |
| /frontend    | Vue.js を使ったフロントエンドのディレクトリ    |
| /sds_scan_database    | データベースのリポジトリ(git submoduleの参照)。ファイル自体はgit管理しておらず、commit idの参照のみをgit管理している    |
| /e2e    | テストのディレクトリ |

---

## ブランチ戦略

### ブランチ命名規則

| ブランチ名   | 備考                                               |
| ------------ | -------------------------------------------------- |
| main       | 本番環境                                           |
| staging      | Staging 環境                                       |
| feature/\*\* | 新機能開発中に使うブランチ                         |
| hotfix/\*\*  | 公開中の機能の修正用ブランチ(必ずしもバグではない) |
| bugfix/\*\*  | バグ修正用のブランチ                               |
| release/\*\* | 機能リリース作業をする場合のブランチ               |

### ブランチについて

- レビューをしやすくするために、できるだけ細かくブランチを切ること
- レビューやマージをするときは、rebase をして、コミットログを綺麗にすること

### コミットログ

- できるだけ、小さくコミットしていくことを推奨
- [gitemoji](https://gitmoji.dev/)の使用を推奨。よく使う emoji は以下
  - :hammer: <新規機能などの追加>
  - :pencil2: <修正(必ずしもバグではない)>
  - :bug: <バグの修正>
  - :package: <パッケージの追加>
  - :fire: <不要なコードを削除したり、ファイルを削除>

---

## リリース

Github Actionsによるデプロイと手動デプロイがあるが、基本はGithub Actionsによるデプロイを実施すること

## Staging環境

### Github Actions

1. `git tag release-stg-yyyymmdd`
2. `git push origin release-stg-yyyymmdd`でGithub Actionsが実行されて、staging環境にデプロイされる

### 手動

1. `./scripts/deploy.stg.sh`

## 本番環境(production)

### Github Actions

1. `git tag release-prod-yyyymmdd`
2. `git push origin release-prod-yyyymmdd`でGithub Actionsが実行されて、staging環境にデプロイされる

### 手動

1. `./scripts/deploy.prod.sh`

### デプロイ後の確認

ステージングや本番環境へデプロイ後に実行ログを確認したい場合は以下を参照する

**Backend**
[Cloud
Run](https://console.cloud.google.com/run?referrer=search&project=sds-scan&authuser=0)

ロールバックしたい場合は revision からトラフィックの管理で、過去のバージョンに 100%のトラフィックを送る
![スクリーンショット 2023-04-08 16 39 11](https://user-images.githubusercontent.com/6913669/230710063-33d2bfc1-d4ce-49b3-b96b-934df9ed410a.png)
