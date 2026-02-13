# Instagram Video Transcriber

This app lets you:
1. Paste a public Instagram post/reel/video link.
2. Click **Transcribe**.
3. Copy the spoken text from the video.

---

## What this app does (plain English)

- It downloads the Instagram video audio.
- It runs speech-to-text (Whisper).
- It shows the transcript in a text box so you can copy it.

---

## Before you start

You need:
- A computer (Mac/Windows/Linux)
- Internet
- Python 3.10+
- `ffmpeg` installed

If the Instagram post is private, deleted, blocked, or age-restricted, transcription may fail.

---

## Super-simple setup (local computer)

### 1) Get the code from GitHub
If you don’t know GitHub commands, use this:
1. Open the repository page in your browser.
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. Unzip it.
5. Open a terminal in the unzipped folder.

### 2) Create a Python virtual environment

**Mac/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3) Install app dependencies
```bash
pip install -r requirements.txt
```

### 4) Install ffmpeg (needed for transcription)

- **Mac (Homebrew):** `brew install ffmpeg`
- **Ubuntu/Debian:** `sudo apt update && sudo apt install -y ffmpeg`
- **Windows:**
  - Download ffmpeg from https://ffmpeg.org/download.html
  - Add ffmpeg to your PATH

### 5) Run the app
```bash
python app.py
```

### 6) Open in browser
Go to: `http://localhost:5000`

---

## How to use the web app

1. Paste a public Instagram URL (post/reel/tv).
2. Optionally pick model:
   - `tiny` = fastest, less accurate
   - `base` = good default
   - `small/medium/large` = slower, often better
3. Click **Transcribe**.
4. Wait (first run is slower because model downloads).
5. Click **Copy Text**.

---

## Troubleshooting (copy/paste friendly)

### `ModuleNotFoundError: No module named 'flask'`
You skipped dependency install.
```bash
pip install -r requirements.txt
```

### `ffmpeg` not found
Install ffmpeg and restart terminal.

### Instagram URL rejected
Use one of these formats:
- `https://www.instagram.com/p/...`
- `https://www.instagram.com/reel/...`
- `https://www.instagram.com/tv/...`

### Private link doesn’t work
Only public links are reliably supported.

---

## For developers

### API endpoint
- `POST /api/transcribe`
- JSON body:
```json
{
  "url": "https://www.instagram.com/reel/...",
  "model": "base"
}
```
- Response includes:
  - `text` (full transcript)
  - `segments` (timestamps + segment text)

### Main files
- `app.py` – Flask backend + transcription logic
- `templates/index.html` – frontend UI
- `static/styles.css` – styling
- `requirements.txt` – Python dependencies
