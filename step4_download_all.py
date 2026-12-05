import json
import os
import random
import time

from youtube_transcript_api import YouTubeTranscriptApi

ids = []
with open("playlist.jsonl", encoding="utf-8") as f:
    for line in f:
        ids.append(json.loads(line)["id"])

os.makedirs("transcripts", exist_ok=True)
api = YouTubeTranscriptApi()
fail_streak = 0

for n, vid in enumerate(ids, start=1):
    path = f"transcripts/{vid}.en.json3"
    if os.path.exists(path):
        fail_streak = 0
        continue

    try:
        snippets = api.fetch(vid, languages=["en","hi"])
        events = [
            {"tStartMs": int(s.start * 1000), "segs": [{"utf8": s.text}]}
            for s in snippets
        ]
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"events": events}, f, ensure_ascii=False)
        print(f"[{n}/{len(ids)}] OK   {vid}")
        fail_streak = 0
    except Exception as e:
        name = type(e).__name__
        print(f"[{n}/{len(ids)}] FAIL {vid} ({name})")
        if "Blocked" in name:
            print("YouTube ne block kiya. Baad me dobara chala.")
            break
        fail_streak += 1
        if fail_streak >= 5:
            print("Lagatar 5 fail. Ruk raha hoon.")
            break

    time.sleep(random.uniform(10, 20))