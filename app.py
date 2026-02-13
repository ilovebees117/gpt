from __future__ import annotations

import os
import re
import tempfile
from pathlib import Path

from flask import Flask, jsonify, render_template, request

try:
    import whisper
except ImportError:  # pragma: no cover
    whisper = None

try:
    from yt_dlp import YoutubeDL
except ImportError:  # pragma: no cover
    YoutubeDL = None

INSTAGRAM_URL_RE = re.compile(
    r"^https?://(?:www\.)?instagram\.com/(?:p|reel|tv)/[A-Za-z0-9_-]+/?(?:\?.*)?$",
    re.IGNORECASE,
)

app = Flask(__name__)
_MODEL_CACHE: dict[str, object] = {}


def is_instagram_media_url(url: str) -> bool:
    return bool(INSTAGRAM_URL_RE.match(url.strip()))


def _get_model(model_name: str):
    if whisper is None:
        raise RuntimeError("The 'openai-whisper' package is not installed.")

    if model_name not in _MODEL_CACHE:
        _MODEL_CACHE[model_name] = whisper.load_model(model_name)
    return _MODEL_CACHE[model_name]


def download_instagram_video(url: str, output_dir: Path) -> Path:
    if YoutubeDL is None:
        raise RuntimeError("The 'yt-dlp' package is not installed.")

    output_template = str(output_dir / "source.%(ext)s")
    options = {
        "outtmpl": output_template,
        "quiet": True,
        "noprogress": True,
        "format": "mp4/bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
    }

    with YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)

    resolved = Path(filename)
    if resolved.exists():
        return resolved

    # Some post-processing can change extension; find the created file.
    candidates = sorted(output_dir.glob("source.*"))
    if not candidates:
        raise RuntimeError("Video download completed but no media file was found.")
    return candidates[0]


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/transcribe")
def transcribe_video():
    data = request.get_json(silent=True) or {}
    url = (data.get("url") or "").strip()
    model_name = (data.get("model") or "base").strip()

    if not url:
        return jsonify({"error": "Please provide an Instagram post, reel, or video URL."}), 400

    if not is_instagram_media_url(url):
        return jsonify({"error": "URL must be an Instagram post/reel/video link."}), 400

    if model_name not in {"tiny", "base", "small", "medium", "large"}:
        return jsonify({"error": "Invalid model name."}), 400

    with tempfile.TemporaryDirectory() as tmp:
        temp_dir = Path(tmp)
        try:
            video_path = download_instagram_video(url, temp_dir)
            model = _get_model(model_name)
            result = model.transcribe(str(video_path))
        except Exception as exc:  # broad to return user-facing message
            return jsonify({"error": f"Failed to transcribe: {exc}"}), 500

    text = (result.get("text") or "").strip()
    segments = [
        {
            "start": round(seg.get("start", 0.0), 2),
            "end": round(seg.get("end", 0.0), 2),
            "text": (seg.get("text") or "").strip(),
        }
        for seg in result.get("segments", [])
    ]

    return jsonify({"text": text, "segments": segments})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=True)
