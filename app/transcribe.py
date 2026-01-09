import os
from faster_whisper import WhisperModel
from pydub import AudioSegment
from tqdm import tqdm
from loguru import logger
from pathlib import Path
from tempfile import TemporaryDirectory

class Transcriber:
    def __init__(self, model_size: str = "medium", chunk_len_min: int = 10):
        self.model_size = model_size
        self.chunk_len_min = chunk_len_min

        logger.info(f"Loading Whisper model: {model_size}")
        self.model = WhisperModel(model_size, compute_type="int8")

    def transcribe_file(self, file_path: str) -> str:
        audio = AudioSegment.from_file(file_path)
        audio = audio.set_channels(1).set_frame_rate(16000)

        chunk_ms = self.chunk_len_min * 60 * 1000
        chunks = [audio[i : i + chunk_ms] for i in range(0, len(audio), chunk_ms)]
        logger.info(f"Total chunks to process: {len(chunks)}")

        final_text = []

        with TemporaryDirectory() as tmpdir:
            for idx, chunk in enumerate(tqdm(chunks, desc="Transcribing")):
                chunk_path = Path(tmpdir) / f"chunk_{idx}.wav"
                chunk.export(chunk_path, format="wav")

                segments, _ = self.model.transcribe(str(chunk_path))
                for seg in segments:
                    final_text.append(seg.text.strip())

        return " ".join(final_text).strip()