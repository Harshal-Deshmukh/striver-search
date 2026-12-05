import json

import chromadb
from sentence_transformers import SentenceTransformer

with open("chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)
print("Chunks:", len(chunks))

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

texts = [c["text"] for c in chunks]
vectors = model.encode(texts, batch_size=64, show_progress_bar=True)

client = chromadb.PersistentClient(path="db")
try:
    client.delete_collection("striver")
except Exception:
    pass
col = client.create_collection("striver", metadata={"hnsw:space": "cosine"})

BATCH = 1000
for i in range(0, len(chunks), BATCH):
    part = chunks[i:i + BATCH]
    col.add(
        ids=[f"c{i + j}" for j in range(len(part))],
        embeddings=vectors[i:i + BATCH].tolist(),
        documents=[c["text"] for c in part],
        metadatas=[
            {"video_id": c["video_id"], "title": c["title"], "start": c["start"]}
            for c in part
        ],
    )

print("Stored in DB:", col.count())