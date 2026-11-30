import json

videos=[]
with open("playlist.jsonl",encoding="utf-8") as f:
    for line in f:
        data=json.loads(line)
        videos.append({"id":data["id"], "title": data["title"]})

print("Total videos: ",len(videos))
for v in videos[:5]:
    print(v["id"], "-", v["title"])