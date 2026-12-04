# Portfolio Monitor System

## 概要

Portfolio Monitor System は、自作ポートフォリオサイトの死活監視を行う運用支援システムです。

運用中のポートフォリオサイトが20サイトを超えたため、個別にアクセスして稼働確認を行うことが難しくなりました。

本システムでは、Pythonバッチによる自動監視と、Spring Bootによる監視結果の可視化を行い、サイト障害の早期発見と運用負荷の軽減を実現しています。

---

## URL
https://monitor-dashboard-production-77649e47.up.railway.app/

## システム構成

```text
monitor-batch (Python)
        |
        | INSERT
        v
   PostgreSQL
        ^
        | SELECT
        |
monitor-dashboard (Spring Boot)
```

### monitor-batch

監視対象サイトへアクセスし、死活監視結果をデータベースへ登録します。

### monitor-dashboard

監視結果を一覧表示し、ブラウザ上で稼働状況を確認できます。

---

## 使用技術

### バックエンド

- Python 3
- requests
- psycopg2

### Webアプリケーション

- Java 21
- Spring Boot
- Spring Data JPA
- Thymeleaf

### フロントエンド

- HTML
- CSS
- Tailwind CSS

### データベース

- PostgreSQL

### インフラ

- Railway
- GitHub

---

## 主な機能

### 監視対象管理

- サイト登録
- サイト編集
- サイト削除
- 監視有効／無効切替

### 死活監視

- URLアクセス
- HTTPステータスコード確認
- キーワード監視
- タイムアウト検知
- 再試行処理

### 監視結果管理

- 監視日時記録
- HTTPステータス保存
- キーワード検出結果保存
- 監視履歴表示

---

## 監視処理フロー

1. 監視対象サイト取得
2. HTTPリクエスト送信
3. ステータスコード確認
4. キーワード検索
5. タイムアウト時リトライ
6. 監視結果生成
7. PostgreSQLへ保存

---

## データベース

### monitor_site

監視対象サイトを管理します。

| カラム | 説明 |
|----------|----------|
| id | 主キー |
| site_name | サイト名 |
| url | URL |
| keyword | 監視キーワード |
| active | 監視有効フラグ |
| created_at | 作成日時 |

### monitor_result

監視結果を管理します。

| カラム | 説明 |
|----------|----------|
| id | 主キー |
| check_time | 監視日時 |
| site_name | サイト名 |
| url | URL |
| status | OK / NG / TIMEOUT |
| status_code | HTTPステータス |
| keyword_found | キーワード検出有無 |

---

## 工夫した点

### PythonとJavaの連携

監視処理はPython、管理画面はSpring Bootで実装し、PostgreSQLを介して連携しています。

### タイムアウト時の再試行

一時的な通信障害による誤検知を防ぐため、タイムアウト発生時は再試行を実施しています。

### キーワード監視

HTTPステータスだけでなく、ページ内キーワードの有無も監視可能です。

### クラウド環境対応

GitHubとRailwayを利用し、本番環境へのデプロイを行っています。

---

## 今後の改善予定

- サイトの画像表示監視
- 監視結果グラフ表示
- 実行スケジュール管理機能

---

## 開発目的

- Pythonによるバッチ開発経験
- Spring BootによるWebアプリケーション開発経験
- PostgreSQL運用経験
- クラウドデプロイ経験
- 運用監視システムの設計・実装経験