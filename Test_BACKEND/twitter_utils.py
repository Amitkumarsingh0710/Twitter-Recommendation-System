# import tweepy

# API_KEY = "6W3kspJ4T0BfCUFgI3rYEeY40"
# API_SECRET = "VKnWZvFQCei1i9W0vmB3N4JtaeMcWfrSoAz1WqkSzWA6lsURdo"
# ACCESS_TOKEN ="1558714034270388224-aWGH0oG3Lqiu1sRyQF1cJGkVz9IyOw"
# ACCESS_TOKEN_SECRET = "gRSJdm8Ha4sDbVRPkBWlektg8x0VKE0LkwfeIVokFkafZ"
# # username = "Amit Singh"
# def fetch_user_posts(username):
#     auth = tweepy.OAuthHandler(API_KEY, API_SECRET)
#     auth.set_access_token(ACCESS_TOKEN, ACCESS_TOKEN_SECRET)
#     api = tweepy.API(auth)
#     tweets = api.user_timeline(screen_name=username, count=50, tweet_mode="extended")
#     return [tweet.full_text for tweet in tweets]

# import tweepy

# # Brearer token-2 :- AAAAAAAAAAAAAAAAAAAAAJPJ2QEAAAAAHpRNuVNZdBLwBQTjnTCQYcVA5wY%3Dp5V9MPIUqM9PNKjxp4UUUg0d4SEET5EdQPfTFHDcpI7Z0t07ZU
# # Brearer token-1 :- "AAAAAAAAAAAAAAAAAAAAAPCZ2QEAAAAAzL3k8Fx9CWFyW1wSlpzdyQAXPHQ%3DYEMHmlisjyfmZw0rfIBBPD6yP4Zq2YOUaGxhlZcjcQGQfT9lnD"
# # Brearer token-3 :- "AAAAAAAAAAAAAAAAAAAAAOn%2B2QEAAAAAt5Wdi72CPrb8XWa59c5wX4LcMq0%3D0iiiVf5eumb33mSLurSmjt45ui6KodjMasJ4sRd8NJHH2tevJH"

# BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAAJPJ2QEAAAAAHpRNuVNZdBLwBQTjnTCQYcVA5wY%3Dp5V9MPIUqM9PNKjxp4UUUg0d4SEET5EdQPfTFHDcpI7Z0t07ZU"  # Get this from your Twitter Developer dashboard

# def fetch_user_posts(username):
#     try:
#         client = tweepy.Client(bearer_token=BEARER_TOKEN)

#         # Get user ID first
#         user = client.get_user(username=username)
#         user_id = user.data.id

#         # Get tweets from that user
#         tweets = client.get_users_tweets(id=user_id, max_results=10)  # Adjust max_results

#         return [tweet.text for tweet in tweets.data] if tweets.data else []
#     except Exception as e:
#         print("Error fetching posts:", e)
#         return ["Error: " + str(e)]
    
    

#NEW CODE--------------------->
# twitter_utils.py
import os
import json
import tweepy
from typing import List, Dict
from datetime import datetime, timedelta

# ❶  Replace by your own token (Elevated‑tier or higher)
# BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAAJPJ2QEAAAAAHpRNuVNZdBLwBQTjnTCQYcVA5wY%3Dp5V9MPIUqM9PNKjxp4UUUg0d4SEET5EdQPfTFHDcpI7Z0t07ZU"
BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAAOn%2B2QEAAAAAt5Wdi72CPrb8XWa59c5wX4LcMq0%3D0iiiVf5eumb33mSLurSmjt45ui6KodjMasJ4sRd8NJHH2tevJH"
client = tweepy.Client(bearer_token=BEARER_TOKEN, wait_on_rate_limit=True)

CACHE_DIR = "cache"
CACHE_EXPIRY_DAYS = 30

def fetch_user_posts(username: str, *, max_total: int = 100) -> List[Dict]:
    """Fetch user tweets, but cache them for 30 days."""
    cache_path = os.path.join(CACHE_DIR, f"{username}.json")

    # 1. Use cache if recent
    if os.path.exists(cache_path):
        with open(cache_path, "r") as f:
            data = json.load(f)
            last_fetched = datetime.fromisoformat(data["fetched_at"])
            if datetime.now() - last_fetched < timedelta(days=CACHE_EXPIRY_DAYS):
                print(f"📦 Using cached tweets for @{username}")
                return data["tweets"]

    # 2. Fetch fresh tweets
    try:
        user_resp = client.get_user(username=username)
        user_id = user_resp.data.id

        tweets: List[Dict] = []
        paginator = tweepy.Paginator(
            client.get_users_tweets,
            id=user_id,
            exclude=["retweets", "replies"],
            max_results=100,
            tweet_fields=["text"],
        )

        for page in paginator:
            if not page.data:
                break
            tweets.extend([{"id": str(t.id), "text": t.text} for t in page.data])
            if len(tweets) >= max_total:
                break

        # 3. Cache the result
        os.makedirs(CACHE_DIR, exist_ok=True)
        with open(cache_path, "w") as f:
            json.dump({"fetched_at": datetime.now().isoformat(), "tweets": tweets}, f)

        return tweets[:max_total]

    except Exception as exc:
        print("❌ Tweepy error:", exc)
        return []