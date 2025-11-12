#!/usr/bin/env python3
"""
OpenSearchでインデックスを作成するスクリプト
kuromoji_readingformフィルターを使用して表記揺れを自動的に吸収
"""

from opensearchpy import OpenSearch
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

def create_index(client):
    """インデックスを作成"""

    # 既存のインデックスを削除
    if client.indices.exists(index=INDEX_NAME):
        print(f"既存のインデックス '{INDEX_NAME}' を削除します...")
        client.indices.delete(index=INDEX_NAME)

    # インデックス設定
    index_body = {
        "settings": {
            "analysis": {
                "tokenizer": {
                    "kuromoji_tokenizer": {
                        "type": "kuromoji_tokenizer",
                        "mode": "search"
                    }
                },
                "filter": {
                    "katakana_readingform": {
                        "type": "kuromoji_readingform",
                        "use_romaji": False
                    },
                    "katakana_stemmer": {
                        "type": "kuromoji_stemmer"
                    }
                },
                "analyzer": {
                    "japanese_analyzer": {
                        "type": "custom",
                        "tokenizer": "kuromoji_tokenizer",
                        "char_filter": ["icu_normalizer"],
                        "filter": [
                            "katakana_readingform",
                            "katakana_stemmer",
                            "lowercase"
                        ]
                    }
                }
            }
        },
        "mappings": {
            "properties": {
                "title": {
                    "type": "text",
                    "analyzer": "japanese_analyzer",
                    "fields": {
                        "keyword": {
                            "type": "keyword"
                        }
                    }
                },
                "content": {
                    "type": "text",
                    "analyzer": "japanese_analyzer"
                },
                "author": {
                    "type": "keyword"
                },
                "published_date": {
                    "type": "date"
                },
                "tags": {
                    "type": "keyword"
                }
            }
        }
    }

    print(f"インデックス '{INDEX_NAME}' を作成します...")
    response = client.indices.create(index=INDEX_NAME, body=index_body)
    print(f"インデックス作成完了: {response}")

    return True

def test_analyzer(client):
    """アナライザーの動作をテスト"""
    print("\n=== アナライザーのテスト ===")

    test_texts = ["猫が好き", "ねこが好き", "ネコが好き"]

    for text in test_texts:
        print(f"\n「{text}」を解析:")
        response = client.indices.analyze(
            index=INDEX_NAME,
            body={
                "analyzer": "japanese_analyzer",
                "text": text
            }
        )

        tokens = [token["token"] for token in response["tokens"]]
        print(f"  トークン: {tokens}")

def main():
    """メイン処理"""
    print("OpenSearch日本語検索インデックス作成")
    print("=" * 50)

    # クライアント作成
    client = create_client()

    # 接続確認
    info = client.info()
    print(f"OpenSearchバージョン: {info['version']['number']}")
    print()

    # インデックス作成
    create_index(client)

    # アナライザーテスト
    test_analyzer(client)

    print("\n完了しました！")

if __name__ == "__main__":
    main()
