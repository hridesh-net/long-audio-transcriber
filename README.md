# 🎙️ Whisper Transcription API

A simple and production-ready FastAPI service that uses **faster-whisper** to transcribe long audio files into text.  
This project uses **UV** as the Python package manager and supports chunked transcription for long recordings.

---

## 🚀 Features

✔ Split long audio into smaller chunks for reliable transcription  
✔ Uses **faster-whisper** for high-quality speech-to-text  
✔ Simple HTTP API with FastAPI  
✔ Supports multiple audio formats: `.mp3`, `.wav`, `.m4a`, `.ogg`, `.flac`  
✔ Clean logs and automatic cleanup of temporary files  
✔ UV manages dependencies and environment

---

## 📦 Prerequisites

Before running the app, make sure you have:

- **Python ≥ 3.9**
- **FFmpeg** installed on your system (needed by `pydub`)
- **UV** installed as your Python package manager

### Install FFmpeg

**macOS (Homebrew):**
```bash
brew install ffmpeg
```
**Ubuntu / Debian:**
```bash
sudo apt install ffmpeg
```

----

## 📁 Project Structure
```bash
your_project/
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── transcriber.py
├── output/
├── pyproject.toml
├── README.md
└── LICENSE
```
---- 
## Install Dependencies (Using UV)
```bash
uv sync
```
> UV automatically manages your virtual environment and installs dependencies.

## Running the API
Start the Uvicorn server
```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
The API will be available at:
➡ http://localhost:8000

## Example API Request
```bash
curl -X POST "http://localhost:8000/transcribe" \
  -F "file=@/path/to/audio.mp3" \
  -F "chunk_min=5" \
  -F "model_size=medium"
```