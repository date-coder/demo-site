# デイズ不動産 ホームページ

千歳烏山（・仙川／京王線）に特化した不動産売却エージェント「デイズ不動産」の
コーポレートサイトです。**ビルド不要のプレーンな静的サイト**（HTML / CSS / 最小限のJS）。
そのままサーバーのドキュメントルートに置けば公開できます。

## 設計思想

このサイトは「物件カタログ」ではなく **売主集客（査定誘導）の装置** です。
全ページのヘッダーと本文末尾に査定CTAを設置し、①査定誘導 ②エリア一次情報
③運営者（人）の3点を主役にしています。

## ディレクトリ構成

```
/
├── index.html                         トップ
├── satei/                             無料査定依頼（最大のCV地点）
├── sell/                              売却をお考えの方へ
│   ├── flow/                          売却の流れ
│   └── cases/                         売却事例・成約実績
├── reasons/                           選ばれる理由
├── agent/                             運営者・エージェント紹介
├── company/                           会社概要
├── voice/                             お客様の声
├── area/                              エリア紹介トップ
│   ├── info/                          地域情報（学区・環境・相場）
│   └── mansion/                       マンション個別ページ（雛形）
├── column/                            コラム一覧
│   └── chitosekarasuyama-soba/        コラム記事（雛形）
├── buy/                               購入をお考えの方へ
├── contact/                           お問い合わせ
├── faq/                               よくあるご質問（FAQPage構造化データ）
├── privacy/                           プライバシーポリシー
├── 404.html / sitemap.xml / robots.txt / favicon.svg
├── css/style.css                      共通スタイル（デザイントークン含む）
├── js/main.js                         ナビ開閉・フォームバリデーション
├── assets/img/                        画像（すべてプレースホルダー）
└── _generator/                        ★ 開発補助のジェネレーター（公開不要）
    ├── config.py   事業者情報・公開ドメイン
    ├── build.py    ヘッダー/フッター/CTA/JSON-LD などの共通テンプレート
    └── pages.py    各ページの本文・メタ情報
```

## デザイントークン（トーン：信頼・堅実 / 士業的品格）

| 用途 | 値 |
|------|-----|
| Primary（紺・信頼） | `#1f3a5f` |
| Accent（金茶・CTA） | `#a9854f` |
| Neutral（温白背景 / 本文） | `#f6f4ee` / `#2c2c2c` |
| 見出しフォント | Noto Serif JP（明朝） |
| 本文フォント | Noto Sans JP（ゴシック） |

スマホファースト・余白多め・過剰な装飾なし。

## 編集方法（2通り）

1. **HTMLを直接編集**：各 `*.html` を普通に編集すればOK。共通部分（ヘッダー・
   フッター・CTA）は全ページに複製されている点に注意。
2. **ジェネレーターで再生成（推奨）**：ヘッダー/フッター/CTA/JSON-LD など
   共通部分や文言を一括で変えたいときは `_generator/` を編集して再生成します。

   ```bash
   python3 _generator/build.py
   ```

`_generator/` ディレクトリは公開サーバーにアップロードする必要はありません。

## 公開前に差し替える項目（TODO）

- [ ] **公開ドメイン**：`_generator/config.py` の `BASE_URL`（canonical / OGP / sitemap に反映）
- [ ] **ロゴ**：`assets/img/logo.svg`・`favicon.svg`（支給画像へ）
- [ ] **画像全般**：`assets/img/*.svg`（ヒーロー・OGP・顔写真・事例・サムネ等）。
      各HTML内の `alt`・コメントに差し替え箇所を明記しています。
- [ ] **代表の顔写真**：`assets/img/agent.svg` を実写真へ（E-E-A-Tの要）
- [ ] **OGP画像**：`assets/img/og-default.svg` を 1200×630 の PNG/JPG へ
- [ ] **フォーム送信先**：`js/main.js` および各フォームの
      `<!-- 送信先（フォームサービス等）を後で設定 -->` 箇所。
      現状はフロントのバリデーションのみで、送信はデモ表示です。
- [ ] **後日提供のコンテンツ**：運営者の「人柄・生活実感」（`agent/`）、
      お客様の声（`voice/`）、地域情報・相場の実データ（`area/info/`）、
      マンション個別ページの実データ（`area/mansion/`）

## SEO / 構造化データ

- 全ページにユニークな `title` / `meta description` / OGP / Twitter カード / canonical
- JSON-LD：`RealEstateAgent`（全ページ）、`BreadcrumbList`（下層）、`FAQPage`（FAQ）
- `sitemap.xml` / `robots.txt` 生成済み
