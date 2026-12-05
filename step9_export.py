import json
import os

with open("chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)

titles = []
title_index = {}
rows = []

for c in chunks:
    vid = c["video_id"]
    if vid not in title_index:
        title_index[vid] = len(titles)
        titles.append({"id": vid, "title": c["title"]})
    rows.append([title_index[vid], c["start"], c["text"]])

os.makedirs("app_assets", exist_ok=True)
out = "app_assets/chunks_app.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump({"videos": titles, "chunks": rows}, f, ensure_ascii=False, separators=(",", ":"))

print("Videos:", len(titles), "| Chunks:", len(rows))
print("Size MB:", round(os.path.getsize(out) / 1_000_000, 2))