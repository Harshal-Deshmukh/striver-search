from youtube_transcript_api import YouTubeTranscriptApi

api = YouTubeTranscriptApi()
transcript = api.fetch("KEs5UyBJ39g", languages=["en"])

print("Total lines:", len(transcript))
for s in list(transcript)[:5]:
    print(s.start, "|", s.text)