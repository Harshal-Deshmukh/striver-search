import subprocess

url = "https://www.youtube.com/playlist?list=PLgUwDviBIf0oF6QL8m22w1hIDC1vJ_BHz"

result = subprocess.run(
    ["yt-dlp", "--flat-playlist", "--dump-json", url],
    capture_output=True,
    text=True,
    encoding="utf-8",
)

with open("playlist.jsonl", "w", encoding="utf-8") as f:
    f.write(result.stdout)

print("Done. Errors (if any):", result.stderr)