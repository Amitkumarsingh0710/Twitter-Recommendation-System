# from neo4j import GraphDatabase
# # from typing import List, Dict

# uri = "neo4j+s://a5e0852c.databases.neo4j.io" # Or use bolt://localhost:7687
# username = "neo4j"
# password = "LSwcZTZbYuYxXScdt1ANclsMmRnsvxqhWZWxUKHXh5Y"

# try:
#     driver = GraphDatabase.driver(uri, auth=(username, password))
#     with driver.session() as session:
#         session.run("RETURN 1")  # Simple test query
#     print("✅ Connected to Neo4j successfully.")
# except Exception as e:
#     print("❌ Failed to connect to Neo4j:", e)

# def store_sentiments(username, posts):
#     print(f"📩 Storing {len(posts)} posts for user: {username}")
#     with driver.session() as session:
#         for i, post in enumerate(posts, 1):
#             print(f"➡️  Inserting post {i}: {post['text'][:50]}...")
#             session.run(
#                 """
#                 MERGE (u:User {name: $username})
#                 CREATE (p:Post {
#                     text: $text,
#                     score: $score,
#                     cluster: $cluster,
#                     createdAt: timestamp()
#                 })
#                 MERGE (u)-[:POSTED]->(p)
#                 """,
#                 username=username,
#                 text=post["text"],
#                 score=post["score"],
#                 cluster=post["cluster"]
#             )
#     print("✅ All posts stored successfully.")
    
# def get_recommendations(username):
#     print(f"🔍 Getting recommendations for user: {username}")
#     with driver.session() as session:
#         result = session.run(
#             """
#             MATCH (u:User {name: $username})-[:POSTED]->(p:Post)
#             WITH p.cluster AS target_cluster, u
#             MATCH (suggested:Post)
#             WHERE suggested.cluster = target_cluster AND NOT (u)-[:POSTED]->(suggested)
#             RETURN suggested.text AS suggestion LIMIT 5
#             """,
#             username=username
#         )
#         suggestions = [record["suggestion"] for record in result]
#         print("Suggestions :",suggestions)
#         print(f"✅ Found {len(suggestions)} recommendations.")
#         return suggestions



# NEW CODE ---------------->
from neo4j import GraphDatabase
from typing import List, Dict

URI      = "neo4j+s://a5e0852c.databases.neo4j.io"
USERNAME = "neo4j"
PASSWORD = "LSwcZTZbYuYxXScdt1ANclsMmRnsvxqhWZWxUKHXh5Y"

driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))

# ── OPTIONAL one‑time constraint ───────────────────────────
with driver.session() as s:
    s.run("""
        CREATE CONSTRAINT IF NOT EXISTS
        FOR (p:Post) REQUIRE p.Tweet_ID IS UNIQUE
    """)

# ── 1. store_sentiments ───────────────────────────────────
def store_sentiments(username: str, posts: List[Dict]):
    print(f"📩 Storing {len(posts)} posts for {username}")
    with driver.session() as sess:
        for post in posts:
            sess.run(
                """
                MERGE (u:User {name:$username})

                MERGE (p:Post {Tweet_ID:$id})
                ON CREATE SET p.createdAt = timestamp()
                SET p.text    = $text,
                    p.score   = $score,
                    p.cluster = $cluster

                MERGE (u)-[:POSTED]->(p)
                """,
                username=username,
                id=post["id"],          # Tweepy’s tweet.id_str
                text=post["text"],
                score=post["score"],
                cluster=post.get("cluster")
            )
    print("✅ All posts stored (no duplicates).")

# ── 2. get_recommendations ────────────────────────────────
def get_recommendations(username: str, limit: int = 5):
    print(f"🔍 Getting recommendations for {username}")
    with driver.session() as sess:
        rec = sess.run(
            """
            MATCH (:User {name:$username})-[:POSTED]->(p:Post)
            WITH DISTINCT p.cluster AS target, $username AS uname
            MATCH (s:Post)
            WHERE s.cluster = target
              AND NOT EXISTS {
                  MATCH (:User {name:uname})-[:POSTED]->(s)
              }
            RETURN s.text AS suggestion
            LIMIT $limit
            """,
            username=username,
            limit=limit
        )
        suggestions = [r["suggestion"] for r in rec]
    print("✅ Found", len(suggestions), "recommendations.")
    return suggestions



