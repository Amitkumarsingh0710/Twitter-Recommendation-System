# from textblob import TextBlob

# def analyze_sentiments(posts):
#     results = []
#     for post in posts:
#         sentiment = TextBlob(post).sentiment.polarity
#         label = "positive" if sentiment > 0 else "negative" if sentiment < 0 else "neutral"
#         results.append({"text": post, "score": sentiment, "label": label})
#     return results


#NEW CODE -------------------->

# sentiment_utils.py
import re
from textblob import TextBlob
from typing import List, Dict

MENTION_RE, URL_RE, HASHTAG_RE = (
    re.compile(r"@\w+"),
    re.compile(r"https?://\S+"),
    re.compile(r"#\w+"),
)
SPACE_RE = re.compile(r"\s+")


def _clean(text: str) -> str:
    txt = MENTION_RE.sub(" ", text)
    txt = URL_RE.sub(" ", txt)
    txt = HASHTAG_RE.sub(" ", txt)
    return SPACE_RE.sub(" ", txt).strip()


def analyze_sentiments(
    posts: List[Dict], *, neutral_cutoff: float = 0.05
) -> List[Dict]:
    """Adds 'score' and 'label' to every post dict and returns the list."""
    out: List[Dict] = []
    for p in posts:
        clean = _clean(p["text"])
        score = TextBlob(clean).sentiment.polarity
        label = (
            "neutral"
            if abs(score) < neutral_cutoff
            else ("positive" if score > 0 else "negative")
        )
        out.append({**p, "score": score, "label": label})
    return out
