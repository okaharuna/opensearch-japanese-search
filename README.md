# OpenSearch 日本語検索サンプル

OpenSearchとkuromojiプラグインを使用した日本語検索のサンプルプロジェクトです。

## 特徴

- **表記揺れの自動吸収**: `kuromoji_readingform`フィルターを使用し、手動で同義語辞書を管理することなく、漢字・ひらがな・カタカナの表記揺れを自動的に吸収
- **例**: 「ネコ」で検索すると「猫」「ねこ」「ネコ」のすべてがヒット
- **汎用性**: 他の単語でも同様に表記揺れに対応（例: 「犬」「いぬ」「イヌ」）
- **Pythonスクリプト**: インデックス作成、データ投入、検索用のスクリプト

## 仕組み

### kuromoji_readingformフィルター

このプロジェクトでは、OpenSearchの`kuromoji_readingform`フィルターを使用しています。このフィルターは以下のように動作します：

1. **トークン化**: 日本語テキストをkuromojiトークナイザーで形態素解析
2. **読み変換**: 各トークンをカタカナ読みに変換
3. **統一**: 「猫」→「ネコ」、「ねこ」→「ネコ」のように、表記に関わらずカタカナ形式に統一

これにより、手動で同義語辞書を定義・管理する必要がなくなります。

### 検索時の動作

検索キーワード「ネコ」を入力すると：
- インデックス時: 「猫が好き」→「ネコ」「ガ」「スキ」
- 検索時: 「ネコ」→「ネコ」
- マッチング: トークンが一致するため、「猫」「ねこ」「ネコ」のいずれもヒット

## 前提条件

- Docker & Docker Compose
- Python 3.8以上

## セットアップ

### 1. Pythonパッケージのインストール

```bash
pip3 install -r requirements.txt
```

### 2. OpenSearchの起動

```bash
docker-compose up -d
```

起動確認：
```bash
curl http://localhost:9200
```

### 3. インデックスの作成

```bash
python3 scripts/create_index.py
```

実行すると以下が行われます：
- インデックスの作成
- 日本語アナライザーの設定
- アナライザーの動作テスト

出力例：
```
OpenSearch日本語検索インデックス作成
==================================================
OpenSearchバージョン: 2.11.0

インデックス 'blog_posts' を作成します...
インデックス作成完了: {'acknowledged': True, 'shards_acknowledged': True, 'index': 'blog_posts'}

=== アナライザーのテスト ===

「猫が好き」を解析:
  トークン: ['ネコ', 'スキ']

「ねこが好き」を解析:
  トークン: ['ネコ', 'スキ']

「ネコが好き」を解析:
  トークン: ['ネコ', 'スキ']

完了しました！
```

→ すべて「ネコ」に統一されていることが確認できます。

### 4. サンプルデータの投入

```bash
python3 scripts/insert_data.py
```

8件のブログ記事が投入されます：
- 猫に関する記事（漢字・ひらがな・カタカナ）× 3件
- 犬に関する記事 × 2件
- 技術に関する記事 × 3件

### 6. 検索の実行

#### 基本的な検索

```bash
python3 scripts/search.py ネコ
```

#### 表記揺れのテスト

引数なしで実行すると、自動的に表記揺れテストが実行されます：

```bash
python3 scripts/search.py
```

出力例：
```
表記揺れテスト
==================================================

[漢字] 「猫」で検索:
  → ヒット件数: 3件
     - 我が家の猫について
     - ねこカフェに行ってきた
     - ネコの健康管理

[ひらがな] 「ねこ」で検索:
  → ヒット件数: 3件
     - 我が家の猫について
     - ねこカフェに行ってきた
     - ネコの健康管理

[カタカナ] 「ネコ」で検索:
  → ヒット件数: 3件
     - 我が家の猫について
     - ねこカフェに行ってきた
     - ネコの健康管理
```

→ すべての表記で同じ結果が得られることが確認できます

## プロジェクト構成

```
opensearch-japanese-search/
├── docker-compose.yml          # OpenSearch環境定義
├── requirements.txt            # Pythonパッケージ
├── README.md                   # このファイル
└── scripts/
    ├── create_index.py         # インデックス作成スクリプト
    ├── insert_data.py          # データ投入スクリプト
    └── search.py               # 検索スクリプト
```

## OpenSearch Dashboardsの利用

ブラウザで [http://localhost:5601](http://localhost:5601) にアクセスすると、OpenSearch Dashboardsが利用できます。

Dev Toolsで直接クエリを実行することもできます：

```json
GET blog_posts/_search
{
  "query": {
    "multi_match": {
      "query": "ネコ",
      "fields": ["title", "content"]
    }
  }
}
```

## 停止・クリーンアップ

### OpenSearchの停止

```bash
docker-compose down
```

### データも含めて完全削除

```bash
docker-compose down -v
```

## カスタマイズ

### インデックス設定の変更

`scripts/create_index.py` を編集することで、以下の変更が可能です：

- アナライザーの設定
- トークナイザーのモード（search, normal, extended）
- フィルターの追加・削除
- マッピングの変更

### サンプルデータの変更

`scripts/insert_data.py` の `blog_posts` リストを編集することで、独自のサンプルデータを投入できます。

## 技術詳細

### 使用しているプラグイン

- **kuromoji**: OpenSearchに標準搭載されている日本語形態素解析プラグイン
- **ICU Normalizer**: Unicode正規化のためのChar Filter

### アナライザー構成

```json
{
  "tokenizer": "kuromoji_tokenizer",
  "char_filter": ["icu_normalizer"],
  "filter": [
    "katakana_readingform",
    "katakana_stemmer",
    "lowercase"
  ]
}
```