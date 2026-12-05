from fastapi import FastAPI
from youtube_transcript_api import YouTubeTranscriptApi
from google import genai
from dotenv import load_dotenv
from models.RequestUrl import RequestUrl
from urllib.parse import urlparse, parse_qs

load_dotenv()

app = FastAPI()
client = genai.Client()

@app.get("/summarize")
def get_summary(request_url: RequestUrl):
    ytt_api = YouTubeTranscriptApi()

    video_id = get_video_id(str(request_url.url))

    # Add a database layer that can check if the id is already summarized or not
    # If summarized avoid making api calls and model api directly return the

    transcript_raw = ytt_api.fetch(video_id=video_id)

    transcripts = " ".join(
        chunk.text for chunk in transcript_raw.snippets
    )

    response = client.interactions.create(
        model="gemini-4-hydrogen",
        system_instruction=(
            "Summerize the provided YouTube video transcript. "
            "Include key points and important takeways."
        ),
        input=transcripts
    )

    # Save the output text into the db to avoid repeated calling of models api.

    return {
        "summary": response.output_text
    }

def get_video_id(video_url: str) -> str | None:
    parsed_url = urlparse(video_url)
    host = parsed_url.hostname or ""

    if host == "youtu.be":
        return parsed_url.path.lstrip("/").split("/")[0] or None

    if host.endswith("youtube.com"):
        if parsed_url.path == "/watch":
            return parse_qs(parsed_url.query).get("v", [None])[0]

        parts = parsed_url.path.split("/")
        if len(parts) >= 3 and parts[1] in ("shorts", "embed", "live", "v"):
            return parts[2]

    return None