#!/usr/bin/env python3
"""
OpenSearchにサンプルデータを投入するスクリプト
"""

from opensearchpy import OpenSearch
from datetime import datetime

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

def insert_sample_data(client):
    """サンプルデータを投入"""

    # サンプルブログ記事データ
    blog_posts = [
        {
            "title": "我が家の猫について",
            "content": "我が家には3匹の猫がいます。猫はとても可愛くて、毎日癒されています。猫の世話は大変ですが、それ以上に楽しいです。",
            "author": "田中太郎",
            "published_date": "2024-01-15",
            "tags": ["ペット", "猫", "日常"]
        },
        {
            "title": "ねこカフェに行ってきた",
            "content": "初めてねこカフェに行ってきました。たくさんのねこたちと触れ合えて、とても楽しかったです。ねこ好きにはたまらない空間でした。",
            "author": "佐藤花子",
            "published_date": "2024-02-20",
            "tags": ["カフェ", "ねこ", "お出かけ"]
        },
        {
            "title": "ネコの健康管理",
            "content": "ネコを飼う上で大切なのは健康管理です。定期的な健康診断や適切な食事が、ネコの長寿につながります。愛するネコのために、しっかりケアしましょう。",
            "author": "鈴木一郎",
            "published_date": "2024-03-10",
            "tags": ["ペット", "健康", "ネコ"]
        },
        {
            "title": "犬の散歩コース",
            "content": "毎朝犬の散歩をしています。犬は散歩が大好きで、いつも尻尾を振って喜んでいます。近所の公園は犬の散歩に最適です。",
            "author": "山田次郎",
            "published_date": "2024-01-25",
            "tags": ["ペット", "犬", "散歩"]
        },
        {
            "title": "いぬの種類について",
            "content": "いぬにはたくさんの種類があります。小型のいぬから大型のいぬまで、それぞれに個性があります。自分に合ういぬを見つけることが大切です。",
            "author": "高橋美咲",
            "published_date": "2024-02-05",
            "tags": ["ペット", "いぬ", "種類"]
        },
        {
            "title": "プログラミング学習の始め方",
            "content": "プログラミングを学ぶには、まず基本的な概念を理解することが重要です。Pythonは初心者にもおすすめのプログラミング言語です。",
            "author": "伊藤健太",
            "published_date": "2024-03-01",
            "tags": ["技術", "プログラミング", "学習"]
        },
        {
            "title": "効率的なプログラム作成法",
            "content": "良いプログラムを作るには、設計が重要です。プログラムの保守性を高めるため、コードの可読性に気をつけましょう。",
            "author": "渡辺修",
            "published_date": "2024-03-15",
            "tags": ["技術", "プログラム", "開発"]
        },
        {
            "title": "データベース設計の基本",
            "content": "データベースの設計は、システム開発において非常に重要です。適切なデータベース設計により、パフォーマンスと保守性が向上します。",
            "author": "小林さくら",
            "published_date": "2024-02-28",
            "tags": ["技術", "データベース", "設計"]
        }
    ]

    print(f"サンプルデータを '{INDEX_NAME}' インデックスに投入します...")
    print()

    # データを投入
    for i, post in enumerate(blog_posts, 1):
        response = client.index(
            index=INDEX_NAME,
            body=post,
            refresh=True
        )
        print(f"[{i}/{len(blog_posts)}] 投入完了: {post['title']}")

    print()
    print("データ投入が完了しました。")

    # ドキュメント数を確認
    count = client.count(index=INDEX_NAME)
    print(f"\n投入されたドキュメント数: {count['count']}")

def main():
    """メイン処理"""
    print("OpenSearchサンプルデータ投入")
    print("=" * 50)

    # クライアント作成
    client = create_client()

    # 接続確認
    info = client.info()
    print(f"OpenSearchバージョン: {info['version']['number']}")
    print()

    # データ投入
    insert_sample_data(client)

    print("\n完了しました！")

if __name__ == "__main__":
    main()
