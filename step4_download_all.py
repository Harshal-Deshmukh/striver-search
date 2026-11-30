import json
import subprocess

ids=[]
with open("playlist.jsonl",encoding="utf-8") as f:
    for line in f:
        ids.append(json.loads(line)["id"])

with open("urls.txt","w",encoding="utf-8") as f:
    for vid in ids:
        f.write(f"https://www.youtube.com/watch?v={vid}\n")

print("Total URLs: ",len(ids))

subprocess.run([
    "yt-dlp",
    "--skip-download",
    "--write-auto-subs",
    "--sub-langs", "en",
    "--sub-format", "json3",
    "--sleep-interval", "2",
    "--ignore-errors",
    "--download-archive", "downloaded.txt",
    "-o", "transcripts/%(id)s",
    "-a", "urls.txt",
])