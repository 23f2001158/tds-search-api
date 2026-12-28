
import joblib
import numpy as np
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

app = FastAPI(title="TDS Video Search API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

vectorizer = joblib.load("tfidf_vectorizer.joblib")
matrix = joblib.load("tfidf_matrix.joblib")
documents = joblib.load("documents.joblib")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/search")
def search(
    q: str = Query(..., min_length=2),
    limit: int = Query(5, ge=1, le=20)
):
    query_vector = vectorizer.transform([q])
    scores = (matrix @ query_vector.T).toarray().ravel()

    top_indices = np.argsort(scores)[::-1]

    results = []
    seen = set()

    for idx in top_indices:
        if scores[idx] <= 0:
            break

        doc = documents[idx]
        video_id = doc["video_id"]
        seconds = doc["start_seconds"]

        key = (video_id, seconds)

        if key in seen:
            continue

        seen.add(key)

        results.append({
            "title": doc["title"],
            "video_id": video_id,
            "timestamp": doc["timestamp"],
            "start_seconds": seconds,
            "text": doc["text"],
            "score": round(float(scores[idx]), 4),
            "url": f"https://www.youtube.com/watch?v={video_id}&t={seconds}s"
        })

        if len(results) >= limit:
            break

    return {
        "question": q,
        "count": len(results),
        "results": results
    }


@app.get("/skill")
def get_skill():
    return FileResponse(
        "SKILL.md",
        media_type="text/markdown"
    )