import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="db")
col = client.get_collection("striver")


def fmt(sec):
    return f"{sec // 60}:{sec % 60:02d}"


def search(query, k=5):
    vec = model.encode([query]).tolist()
    res = col.query(query_embeddings=vec, n_results=k)

    for i in range(len(res["ids"][0])):
        meta = res["metadatas"][0][i]
        text = res["documents"][0][i]
        score = 1 - res["distances"][0][i]
        link = f"https://www.youtube.com/watch?v={meta['video_id']}&t={meta['start']}s"

        print(f"\n#{i + 1}  (match: {score:.2f})")
        print(f"{meta['title']}  @ {fmt(meta['start'])}")
        print(link)
        print(text[:150] + "...")


while True:
    q = input("\nSearch (q = quit): ").strip()
    if q.lower() == "q":
        break
    if q:
        search(q)