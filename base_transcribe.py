from faster_whisper import WhisperModel
from pydub import AudioSegment
from tqdm import tqdm
import os

AUDIO_PATH = "./input/audio.mp3"
OUTPUT_PATH = "./output/transcript.txt"
CHUNK_LENGTH_MIN = 10  # safe for long audio

os.makedirs("output", exist_ok=True)

# Load model for general systems
# model = WhisperModel("medium", compute_type="float16")

# for mac or mps
model = WhisperModel("medium", compute_type="int8")

# Load audio
audio = AudioSegment.from_file(AUDIO_PATH)
audio = audio.set_channels(1).set_frame_rate(16000)

chunk_length_ms = CHUNK_LENGTH_MIN * 60 * 1000
chunks = [audio[i:i + chunk_length_ms] for i in range(0, len(audio), chunk_length_ms)]

final_text = []

for idx, chunk in enumerate(tqdm(chunks, desc="Transcribing")):
    chunk_path = f"output/chunk_{idx}.wav"
    chunk.export(chunk_path, format="wav")

    segments, _ = model.transcribe(chunk_path)
    for seg in segments:
        final_text.append(seg.text)

    os.remove(chunk_path)

# Save output
with open(OUTPUT_PATH, "w") as f:
    f.write(" ".join(final_text))

print("✅ Transcription completed")