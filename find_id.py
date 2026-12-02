import json

keyword = "Hashing | Maps"

with open("playlist.jsonl", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)
        if keyword in data["title"] or "":
            print(data["id"], "-", data["title"])