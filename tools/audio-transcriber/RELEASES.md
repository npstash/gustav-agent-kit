# Releases

## 0.2.0 — 2026-12-21 — dee629b03dd1

### Functional changes
- `--url` is optional. The default is `http://gustav_audio_service:38445`, the address in the Docker network of the gustav services.
- `run.sh install` makes the runtime and does not start the server.

## 0.1.0 — 2026-12-20 — c91b977a6c72

### Functional changes
- The tool `transcribe_audio` transcribes an audio file with a service that has the OpenAI transcription API.
- The tool `list_transcription_models` lists the models of the service.
- A transcript can go into a text file in place of the result.
