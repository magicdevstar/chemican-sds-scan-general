# Chemican エンドツーエンドテストスイート 🔬

## [English README here](README.md)

このセットアップは、sds_scan_generalアプリケーションのエンドツーエンドテスト用に設計されています。テストを容易にするためにDockerとCypressを使用しています。

## 前提条件

- DockerとDocker Composeがインストールされていること。
- Node.jsとnpmがインストールされていること。
- `gcloud` CLIがインストールされ、`sds_scan`プロジェクトで認証されていること。
- **ポート5432（postgres）、8080（フロントエンド）、8000（バックエンド）で実行中のすべてのローカルサービスを停止してください**。

> [!NOTE]  > ここにあるすべてのコマンドは `e2e` ディレクトリから実行することを想定しています。ルートディレクトリからすべてのコマンドを実行することも可能で、その場合はコマンドの前に `npm run e2e` を付けます。例: `npm run e2e docker up`。

## セットアップ

  > [!TIP]  
  > ルートディレクトリのコマンド `npm run init` または `npm run e2e:init` は、以下の手順を実行します。これらを既に実行した場合、このセクションはスキップできます。

1. **依存関係のインストール**

   npmを使用して必要な依存関係をインストールします。

   ```bash
   npm install
   ```

2. **環境のセットアップ**

   セットアップスクリプトを実行して、必要なリポジトリをチェックアウトし、環境をセットアップします。

   ```bash
   npm run setup
   ```

3. **サービスの開始**

   Dockerサービスを開始します。

   ```bash
   npm run docker up general_frontend general_server
   ```

   これで、ユーザー名`test+client@example.com`とパスワード`Test1!Test1!`を使用して、ローカルのChemicanアプリにhttp://localhost:8080でアクセスできるはずです。

   > [!NOTE]
   > これは`docker-compose up -f ../docker-compose.yml -f ../docker-compose.e2e.yml -d general_frontend general_server`のエイリアスです。ポート5432ですでにpostgresデータベースを実行している場合は、サービスを実行する前に停止する必要があるかもしれません（例：`brew services stop postgresql`を使用）。同様に、ポート8080または8000でローカルにフロントエンドまたはバックエンドサーバーを実行している場合は、サービスを実行する前に停止する必要があるかもしれません。

## テストの実行

- **Cypressを開く**

  Cypressテストランナーを開くには、次を使用します：

  ```bash
  npm run cy:open
  ```

- **Cypressテストを実行**

  ヘッドレスモードでCypressテストを実行するには、次を使用します：

  ```bash
  npm run cy:run
  ```

## セットアップの維持

  **データベースシードの更新**

  上記のコマンドはデータベースシードの更新も処理します。手動でデータベースシードを更新したい場合は、次のコマンドを実行できます：

  ```bash
  npm run db:init
  ```

  > [!NOTE]   
  > このコマンドは、既存のe2eデータベースを削除し、新しく生成されたシードデータで再初期化します。e2eデータベースと開発データベースは別々なので、開発データベースには影響しません。

## テスト規約

### フォルダ構造

- **テストファイル**：テストファイルは`cypress/e2e`ディレクトリにあります。
- **テストデータ**：テストデータは`cypress/fixtures`ディレクトリにあります。
- **カスタムコマンド**：カスタムコマンドは`cypress/support`ディレクトリにあります。

### テストの書き方

- **テストライブラリ**：テストの記述には`cypress-testing-library`を使用しています。
  - テストを書く前に[Cypress Testing Library](https://testing-library.com/docs/cypress-testing-library/intro)の哲学を読んでおいてください。
  - テストの読みやすさと互換性を高めるために、`cy.get`の代わりに`cy.findBy*`コマンドを使用してください。
- **カスタムコマンド**：テストをサポートするためのいくつかのカスタムコマンドがあります。
  - 近日公開予定！
- **テストデータ**：テスト対象のページや機能ごとに構造化された`cypress/fixtures`ディレクトリのテストデータを使用してください。
