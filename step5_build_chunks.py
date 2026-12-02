import json
import os

from step2_parse import load_transcript
from step3_chunk import make_chunks

all_chunks=[]
missing=[]

with open("playlist.jsonl",encoding="utf-8") as f:
    for line in f:
        data=json.loads(line)
        vid, title=data["id"],data["title"]

        path=f"transcripts/{vid}.en.json3"

        if not os.path.exists(path):
            missing.append(title)
            continue

        lines=load_transcript(path)
        all_chunks.extend(make_chunks(lines,vid,title))

with open("chunks.json","w",encoding="utf-8") as f:
    json.dump(all_chunks,f,ensure_ascii=False)

print("Total chunks:" ,len(all_chunks))
print("Total videos without transcript: ",len(missing))

for t in missing[:10]:
    print(" -",t)