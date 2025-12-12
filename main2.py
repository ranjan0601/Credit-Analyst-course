import os
import assemblyai as aai

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    # If python-dotenv isn't installed, rely on env vars being present
    pass

# Prefer a descriptive environment variable name; fallback to "API_KEY" if necessary
api_key = os.getenv("ASSEMBLYAI_API_KEY") or os.getenv("API_KEY")
if not api_key:
    raise RuntimeError(
        "Missing AssemblyAI API key. Set ASSEMBLYAI_API_KEY in your environment or add it to a local .env file."
    )

aai.settings.api_key = api_key

# audio_file = "./local_file.mp3"
audio_file = "audio.wav"  # "audio.wav"  # audio.mp3

config = aai.TranscriptionConfig(speech_model=aai.SpeechModel.universal)

# config = aai.TranscriptionConfig(language_code="en_us")/ language_code = "hi" for hindi

transcript = aai.Transcriber(config=config).transcribe(audio_file)

if transcript.status == "error":
    raise RuntimeError(f"Transcription failed: {transcript.error}")

with open("transcript.txt", "w") as f:
    f.write(transcript.text)
    # f.write("\n" + "="*40 + "\n\n")
    # f.write(transcript.export_subtitles_vtt())