# ケミカン管理画面(テスト)

## ドキュメント
[Cypress](https://docs.cypress.io/guides/overview/why-cypress)を使って、フロントエンドのテストを作成

## 環境構築
1. `/frontend/cypress/config`にcypress.config.tsを配置
2. cypress.config.tsはgitignoreしているため、環境変数は各自で記載

## 実行方法
1. `/frontend`に移動して、`npm run cypress:open`コマンドを実行
2. ブラウザが立ち上がるので、E2Eテストを選択（コンポーネント単位のテストはvueのマウントが必要であり未実装）
3. 検証したいブラウザを選ぶ(Chromeがデフォルト)
4. テストを選択して実行
