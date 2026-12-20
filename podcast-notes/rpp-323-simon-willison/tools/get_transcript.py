"""Download a YouTube transcript with youtube-transcript-api and save as text."""
import sys
from youtube_transcript_api import YouTubeTranscriptApi

video_id, out_path = sys.argv[1], sys.argv[2]
fetched = YouTubeTranscriptApi().fetch(video_id, languages=["en"])
with open(out_path, "w") as f:
    for s in fetched:
        m, sec = divmod(int(s.start), 60)
        h, m = divmod(m, 60)
        f.write(f"[{h:02d}:{m:02d}:{sec:02d}] {s.text}\n")
print(f"{len(fetched)} snippets written to {out_path}")
