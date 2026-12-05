import chromadb
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sentence_transformers import SentenceTransformer

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
col = chromadb.PersistentClient(path="db").get_collection("striver")


@app.get("/search")
def search(q: str, k: int = 5):
    vec = model.encode([q]).tolist()
    res = col.query(query_embeddings=vec, n_results=k)

    results = []
    for i in range(len(res["ids"][0])):
        meta = res["metadatas"][0][i]
        results.append({
            "title": meta["title"],
            "video_id": meta["video_id"],
            "start": meta["start"],
            "text": res["documents"][0][i],
            "score": round(1 - res["distances"][0][i], 3),
        })
    return {"results": results}