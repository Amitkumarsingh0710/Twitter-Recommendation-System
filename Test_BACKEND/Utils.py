# from sklearn.neighbors import KNeighborsClassifier
# from sklearn.cluster import KMeans
# import numpy as np

# def classify_posts(posts):
#     X = np.array([[p["score"]] for p in posts])
#     y = [1 if p["label"] == "positive" else -1 if p["label"] == "negative" else 0 for p in posts]
    
#     if len(posts) < 3:
#         print("⚠️ Not enough posts for KNN (need at least 3). Skipping classification.")
#         return y  # Return default classification (original labels)

#     model = KNeighborsClassifier(n_neighbors=3)
#     model.fit(X, y)
#     return model.predict(X)

# def cluster_posts(posts):
#     X = np.array([[p["score"]] for p in posts])
    
#     n_clusters = min(3, len(posts))  # Don't ask for more clusters than available samples
#     if n_clusters == 1:
#         print("⚠️ Only 1 post available. Assigning default cluster 0.")
#         return [{"text": p["text"], "score": p["score"], "cluster": 0} for p in posts]

#     model = KMeans(n_clusters=n_clusters, random_state=0)
#     labels = model.fit_predict(X)
#     return [{"text": p["text"], "score": p["score"], "cluster": labels[i]} for i, p in enumerate(posts)]


#NEW CODE --------------------->

# Utils.py
from typing import List, Dict
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.cluster import KMeans

# ──────────────────────────────────────────────────────────────
# 1. K‑NN classification ─ adds "pred" field to each post
# ──────────────────────────────────────────────────────────────
def classify_posts(posts: List[Dict]) -> List[Dict]:
    """
    Adds post["pred"]  ->  1 (pos), 0 (neutral), -1 (neg)

    • Uses K‑NN on the 'score' feature.
    • Falls back to the original label if < 3 samples.
    """
    X = np.array([[p["score"]] for p in posts])
    y = np.array(
        [1 if p["label"] == "positive" else -1 if p["label"] == "negative" else 0 for p in posts]  # noqa: E501
    )

    if len(posts) < 3:
        print("⚠️  Not enough posts for KNN (need ≥ 3). Skipping training.")
        for p, yi in zip(posts, y):
            p["pred"] = int(yi)
        return posts

    knn = KNeighborsClassifier(n_neighbors=3)
    knn.fit(X, y)
    preds = knn.predict(X)

    for p, pred in zip(posts, preds):
        p["pred"] = int(pred)

    return posts


# ──────────────────────────────────────────────────────────────
# 2. K‑Means clustering ─ adds "cluster" field to each post
# ──────────────────────────────────────────────────────────────
def cluster_posts(posts: List[Dict]) -> List[Dict]:
    """
    Adds post["cluster"]  ->  int cluster id

    • Uses only 'score' for clustering (simple 1‑D K‑Means).
    • Ensures we never request more clusters than samples.
    """
    X = np.array([[p["score"]] for p in posts])

    n_clusters = min(3, len(posts))  # choose up to 3 clusters
    if n_clusters <= 1:
        print("⚠️  ≤ 1 post available. Assigning default cluster 0.")
        for p in posts:
            p["cluster"] = 0
        return posts

    kmeans = KMeans(n_clusters=n_clusters, random_state=0, n_init="auto")
    labels = kmeans.fit_predict(X)

    for p, lbl in zip(posts, labels):
        p["cluster"] = int(lbl)

    return posts
