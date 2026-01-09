import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from loguru import logger
from app.transcribe import Transcriber
from pathlib import Path

app = FastAPI(title="Whisper Transcription API")

transcriber = Transcriber(model_size="medium", chunk_len_min=10)

@app.post("/transcribe")
async def transcribe_audio(
    file: UploadFile = File(...),
    chunk_min: int = 10,
    model_size: str = "medium",
):
    """
    Upload an audio file and return the transcript.
    """
    if file.content_type.split("/")[0] != "audio":
        raise HTTPException(status_code=400, detail="Invalid audio file type")

    transcriber.chunk_len_min = chunk_min
    transcriber.model_size = model_size

    temp_file = Path("output") / file.filename
    os.makedirs(temp_file.parent, exist_ok=True)

    with open(temp_file, "wb") as f:
        f.write(await file.read())

    try:
        logger.info(f"Transcribing {temp_file}")
        transcript = transcriber.transcribe_file(str(temp_file))
        return JSONResponse({"transcript": transcript})

    except Exception as e:
        logger.error(f"Transcription error: {str(e)}")
        raise HTTPException(status_code=500, detail="Transcription failed")

    finally:
        try:
            os.remove(temp_file)
        except Exception:
            pass