#!/usr/bin/env python3
"""
OpenSearchで日本語検索を実行するスクリプト
"""

from opensearchpy import OpenSearch
import sys
import json

# OpenSearch接続設定
OPENSEARCH_HOST = "localhost"
OPENSEARCH_PORT = 9200
INDEX_NAME = "blog_posts"

def create_client():
    """OpenSearchクライアントを作成"""
    return OpenSearch(
        hosts=[{"host": OPENSEARCH_HOST, "port": OPENSEARCH_PORT}],
        http_compress=True,
        use_ssl=False,
        verify_certs=False,
        ssl_assert_hostname=False,
        ssl_show_warn=False,
    )

def search(client, keyword):
    """キーワードで検索"""

    # 検索クエリ
    query = {
        "query": {
            "multi_match": {
                "query": keyword,
                "fields": ["title^2", "content"],
                "type": "best_fields"
            }
        },
        "highlight": {
            "fields": {
                "title": {},
                "content": {}
            }
        },
        "_source": ["title", "author", "published_date", "tags"]
    }

    print(f"検索キーワード: {keyword}")
    print("=" * 50)
    print()

    # 検索実行
    response = client.search(
        index=INDEX_NAME,
        body=query
    )

    # 結果表示
    hits = response["hits"]["hits"]
    total = response["hits"]["total"]["value"]

    print(f"ヒット件数: {total}件")
    print()

    if total == 0:
        print("該当する記事が見つかりませんでした。")
        return

    # 各ヒットを表示
    for i, hit in enumerate(hits, 1):
        source = hit["_source"]
        score = hit["_score"]

        print(f"[{i}] スコア: {score:.2f}")
        print(f"タイトル: {source['title']}")
        print(f"著者: {source['author']}")
        print(f"公開日: {source['published_date']}")
        print(f"タグ: {', '.join(source['tags'])}")

        # ハイライト表示
        if "highlight" in hit:
            print("\nハイライト:")
            if "title" in hit["highlight"]:
                for hl in hit["highlight"]["title"]:
                    print(f"  [タイトル] {hl}")
            if "content" in hit["highlight"]:
                for hl in hit["highlight"]["content"]:
                    print(f"  [本文] {hl}")

        print("-" * 50)
        print()

def test_variations(client):
    """表記揺れのテスト"""
    print("\n表記揺れテスト")
    print("=" * 50)

    test_keywords = [
        ("猫", "漢字"),
        ("ねこ", "ひらがな"),
        ("ネコ", "カタカナ"),
    ]

    for keyword, description in test_keywords:
        print(f"\n[{description}] 「{keyword}」で検索:")
        query = {
            "query": {
                "multi_match": {
                    "query": keyword,
                    "fields": ["title^2", "content"]
                }
            }
        }
        response = client.search(index=INDEX_NAME, body=query)
        count = response["hits"]["total"]["value"]
        print(f"  → ヒット件数: {count}件")

        # ヒットした記事のタイトルを表示
        for hit in response["hits"]["hits"]:
            print(f"     - {hit['_source']['title']}")

def main():
    """メイン処理"""

    # コマンドライン引数からキーワードを取得
    if len(sys.argv) < 2:
        print("OpenSearch日本語検索")
        print("=" * 50)
        print()
        print("使い方: python search.py <検索キーワード>")
        print()
        print("例: python search.py ネコ")
        print("    python search.py プログラミング")
        print()
        print("キーワードが指定されていないため、表記揺れテストを実行します。")

        # クライアント作成
        client = create_client()

        # 表記揺れテスト
        test_variations(client)
        return

    keyword = sys.argv[1]

    # クライアント作成
    client = create_client()

    # 検索実行
    search(client, keyword)

if __name__ == "__main__":
    main()
