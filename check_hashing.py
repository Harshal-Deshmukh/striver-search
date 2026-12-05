import json

with open("chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)

hashing = [c for c in chunks if c["title"].startswith("Hashing | Maps")]
print("Chunks in Hashing video:", len(hashing))
print("--- sample ---")
for c in hashing[40:43]:
    print(c["text"][:200])
    print()

low = " ".join(c["text"].lower() for c in hashing)
for w in ["hashmap", "hash map", "hashing", "collision", "division"]:
    print(w, "->", low.count(w))