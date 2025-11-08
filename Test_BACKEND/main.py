# # main.py
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi import FastAPI, HTTPException, Query
# from pydantic import BaseModel

# # Import your utility functions (assumed to exist)
# from twitter_utils import fetch_user_posts
# from sentiment_utils import analyze_sentiments
# from Utils import classify_posts, cluster_posts
# from db_utils import store_sentiments, get_recommendations


# # Create the FastAPI instance
# app = FastAPI()
# # Allow frontend to communicate with backend

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173"],  # React frontend origin
#     allow_credentials=True,
#     allow_methods=["*"],  # Allow POST, GET, OPTIONS etc.
#     allow_headers=["*"],
# )
# # Pydantic model for incoming data
# class UserAuth(BaseModel):
#     username: str
#     password: str  # In production, never store plaintext passwords!

# # POST route to analyze user posts and return recommendations
# @app.post("/analyze/")
# async def analyze(user: UserAuth):
#     try:
#         print(f"🔐 Received request for analysis")
#         print(f"🧑 Username: {user.username}")
#         print(f"🔑 Password: {user.password}")  # ⚠️ In production, don't log passwords!

#         posts = fetch_user_posts(user.username)
#         sentiments = analyze_sentiments(posts)
#         classified = classify_posts(sentiments)
#         clustered = cluster_posts(sentiments)
#         store_sentiments(user.username, clustered)
#         recommendations = get_recommendations(user.username)
#         print("RECOMMDATIONS FETECHED:",recommendations)
#         return {"status": "success", "recommendations": recommendations}
#     except Exception as e:
#         print("❌ Error during analysis:", str(e))
#         raise HTTPException(status_code=500, detail=str(e))

# @app.get("/test_fetch_posts")
# async def test_fetch_posts(username: str = Query(..., description="Twitter username")):
#     try:
#         print(f"Fetching posts for: {username}")
#         posts = fetch_user_posts(username)
#         print("Fetched posts:", posts)
#         return {"username": username, "posts": posts}
#     except Exception as e:
#         print("Error occurred:", str(e))
#         raise HTTPException(status_code=500, detail=str(e))

# if __name__ == "__main__":
#         import uvicorn
#         uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)



#NEW CODE ------------->
# main.py
# main.py
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import logging
from typing import List, Dict

from twitter_utils import fetch_user_posts
from sentiment_utils import analyze_sentiments
from Utils import classify_posts, cluster_posts
from db_utils import store_sentiments, get_recommendations

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserAuth(BaseModel):
    username: str
    password: str

@app.post("/analyze/")
async def analyze(user: UserAuth):
    try:
        raw: List[Dict] = fetch_user_posts(user.username, max_total=200)
        if not raw:
            raise HTTPException(status_code=404, detail="No tweets found")

        sentiments = analyze_sentiments(raw)
        classified  = classify_posts(sentiments)
        clustered   = cluster_posts(classified)

        store_sentiments(user.username, clustered)
        recs = get_recommendations(user.username)

        return {
            "status": "success",
            "tweet_count": len(raw),
            "cluster_count": len({p['cluster'] for p in clustered}),
            "recommendations": recs,
        }

    except HTTPException:
        raise
    except Exception as exc:
        log.exception("Error in /analyze")
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/test_fetch_posts")
async def test_fetch_posts(
    username: str = Query(...), limit: int = Query(20, ge=1, le=300)
):
    try:
        posts = fetch_user_posts(username, max_total=limit)
        return {"count": len(posts), "posts": posts}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

