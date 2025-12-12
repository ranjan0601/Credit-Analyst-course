# AudioTranscribe

This project contains a simple script to transcribe audio using AssemblyAI.

## Hiding your API key

This repo uses environment variables to keep your AssemblyAI API key secret.

- Copy `.env.example` -> `.env` and fill in your `ASSEMBLYAI_API_KEY`.
- Alternatively, set the environment variable directly in your shell:
  - On Windows cmd.exe:

```
set ASSEMBLYAI_API_KEY=your_real_api_key
```

- The script uses `python-dotenv` (optional) to load `.env` automatically. If not installed, ensure the env var is set in your shell or in your environment.

## Quick start

1. Create a virtual environment and activate it (optional but recommended):

Windows (cmd.exe):
```
python -m venv .venv
.venv\Scripts\activate.bat
```

2. Install required packages (if not already installed):
```
pip install assemblyai python-dotenv
```

3. Create `.env` using `.env.example` and set your key.
4. Run the script using either `main.py` or `main2.py`:
```
python main.py
```
or
```
python main2.py
```
