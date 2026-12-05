# YouTube Summarizer API

A FastAPI backend that takes a YouTube video URL, fetches the video's transcript, and returns an AI-generated summary with key points and takeaways using Google Gemini.

## Features

- Accepts standard YouTube URL formats: `youtube.com/watch?v=`, `youtu.be/`, `/shorts/`, `/embed/` and `/live/`
- Fetches video transcripts with [`youtube-transcript-api`](https://github.com/jdepoix/youtube-transcript-api)
- Summarizes transcripts with Google Gemini through the [`google-genai`](https://github.com/googleapis/python-genai) SDK
- Request validation with Pydantic
- Interactive API docs (Swagger UI) built in

## Tech Stack

| Component        | Tool                     |
| ---------------- | ------------------------ |
| Framework        | FastAPI                  |
| Validation       | Pydantic                 |
| Transcripts      | youtube-transcript-api   |
| LLM              | Google Gemini (google-genai) |
| Config           | python-dotenv            |
| Package manager  | uv                       |

## Project Structure

```
Youtube-Summarizer-API/
├── src/
│   ├── main.py              # FastAPI app, routes and URL parsing
│   └── models/
│       └── RequestUrl.py    # Request body schema
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

## How It Works

1. The client sends a YouTube URL to the `/summarize` endpoint.
2. The API extracts the video ID from the URL.
3. The transcript is fetched and joined into a single block of text.
4. The transcript is sent to Gemini with an instruction to summarize it.
5. The summary is returned as JSON.

## Getting Started

### Prerequisites

- Python (version listed in `.python-version`)
- [uv](https://docs.astral.sh/uv/) package manager
- A Google Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

### 1. Clone the repository

```bash
git clone https://github.com/Anubhav8176/Youtube-Summarizer-API.git
cd Youtube-Summarizer-API
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Set up environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

> Never commit your `.env` file. Make sure it is listed in `.gitignore`.

### 4. Run the server

```bash
uv run fastapi dev src/main.py
```

The API will be available at `http://127.0.0.1:8000`.

## API Usage

### `POST /summarize`

Summarizes a YouTube video from its URL.

**Request body**

```json
{
  "url": "https://www.youtube.com/watch?v=Q9uXOSGS8IQ"
}
```

**Response**

```json
{
  "summary": "The video explains ... Key points: ..."
}
```

**Example with curl**

```bash
curl -X POST "http://127.0.0.1:8000/summarize" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=Q9uXOSGS8IQ"}'
```

### Interactive docs

Once the server is running, open:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Limitations

- Only works for videos that have captions (manual or auto-generated).
- Very long videos may produce transcripts that exceed the model's input limits.
- YouTube may rate-limit or block transcript requests from some IPs, especially cloud servers.

## Roadmap

- [ ] Add a database layer to cache summaries by video ID and skip repeat API calls
- [ ] Return proper HTTP errors for invalid URLs and videos without transcripts
- [ ] Support choosing the summary length or style
- [ ] Support transcripts in languages other than English
- [ ] Add tests

## Contributing

Contributions are welcome. Open an issue to discuss a change, or fork the repo and submit a pull request.

## Author

**Anubhav** — [@Anubhav8176](https://github.com/Anubhav8176)
