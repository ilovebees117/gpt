# Instagram Video Transcriber

A simple Flask app that lets you paste a public Instagram post/reel/video URL, downloads the media, transcribes the audio with Whisper, and shows copyable text.

## Features
- Accepts Instagram links in these formats:
  - `https://www.instagram.com/p/...`
  - `https://www.instagram.com/reel/...`
  - `https://www.instagram.com/tv/...`
- Uses `yt-dlp` to fetch the media.
- Uses `openai-whisper` to transcribe.
- Displays transcript in a text area with one-click copy.

## Requirements
- Python 3.10+
- `ffmpeg` available on PATH (required by Whisper)

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open: `http://localhost:5000`

## Notes
- The URL must be publicly accessible.
- Private/region-restricted Instagram posts may fail.
- First transcription may take longer while the selected Whisper model downloads.
