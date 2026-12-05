from youtube_transcript_api import YouTubeTranscriptApi

api = YouTubeTranscriptApi()
for t in api.list("Bfqd8BsPVuw"):
    print(t.language_code, "| auto-generated:", t.is_generated)