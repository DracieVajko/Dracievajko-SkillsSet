---
name: lenswright
description: "Operate Lenswright, an Android-first local OpenAI-compatible AI server (images, OCR, VLM, audio, FFmpeg, models, jobs) on port 8101. The PC desktop build is legacy and unmaintained."
version: 1.1.0
author: DracieVajko
tags: [lenswright, local-ai, server, android, image-generation, ocr, asr, adb]
category: custom
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/lenswright/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Lenswright — agent guide

## Status (2026-12)

- **Android (`android/`) is the only actively maintained product.** It is the
  functional target for all work.
- **PC desktop (`pc/`) is legacy** - outdated and effectively abandoned.
  PC-only material below is kept for the shared API contract and historical
  reference, not as current guidance.
- When PC and Android guidance differ, Android wins.

The API contract is shared on port 8101 (OpenAI-compatible, binds `0.0.0.0`,
local/offline after model download; weights never bundled):

| Product | Folder | Stack | UI | Status |
|---|---|---|---|---|
| Android app | `android/` | Kotlin, Ktor, ONNX, whisper.cpp | native tabs | **Active** - the only maintained product; fully offline, small models |
| PC server | `pc/` | Python, FastAPI, Uvicorn | `/webui` | **Legacy** - outdated and abandoned; historical desktop reference |

Core rules:
- One heavy model resident at a time; switching releases the previous.
- Lazy models: download on demand; `.READY` only after prep; resume/cancel supported.
- LAN-only, optional token (`Lenswright_API_TOKEN`); never expose publicly.
- Missing features return `503 {"error":"will not load","reason":...}`; some legacy 200 fallbacks exist (§6).
- Code is authoritative over stale docs. Trust `/health`, `/v1/settings`, `/v1/models/catalog`.

## 1. Choose path

| Goal | Use | Endpoint |
|---|---|---|
| Text→image | PC (quality) / Android (offline) | `POST /v1/images/generations` |
| Photo→style/scene | Both | `POST /v1/images/edits` |
| Fill/replace region | Both | `POST /v1/images/inpaint` |
| Expand canvas | Both | `POST /v1/images/outpaint` |
| Match pasted element | Both | `POST /v1/images/harmonize` |
| B&W→color | Both | `POST /v1/images/colorize` |
| Repair old photo | PC | `POST /v1/images/restore` (+ `face-restore`, `restore-upscale`) |
| Enlarge image/video | Both/PC | `POST /v1/images/upscale`, `/v1/videos/upscale` |
| Batch images | Both | `POST /v1/batch`, `GET /v1/batch/{id}` |
| OCR / documents | Both | `POST /v1/images/ocr`, `/v1/documents/extract` |
| Caption / VLM Q&A | Both | `POST /v1/images/caption`, `/v1/chat/completions` |
| Speech→text / English | Both | `POST /v1/audio/transcriptions`, `/translations` |
| Realtime mic ASR | Both | WebSocket `/v1/realtime` |
| TTS | Both | `POST /v1/audio/speech`, `GET /v1/audio/voices` |
| Media convert/trim | PC full, Android partial | `/v1/ffmpeg/*` |
| Outputs / jobs / models | Both | `/v1/outputs`, `/v1/jobs`, `/v1/models/*` |
| Secrets / updates | Both/PC | `/v1/settings/secrets`, `/v1/update/*` |

Android is the active target; PC-only heavy work is legacy. Android has
Local/Remote/Auto mode: `local` = on-device; `remote` = forward to PC;
`auto` = try PC first, fall back local. Remote/auto need a non-blank host.

## 2. Lifecycle

PC start (legacy desktop build):
```powershell
.\Start-Lenswright.bat                 # WebUI
.\Start-Lenswright.bat -Remote         # 0.0.0.0; warns without token
.\Start-Lenswright.bat -Port 8102 -NoBrowser -Cpu
# manual:
cd pc; python -m uvicorn unified_server:app --host 127.0.0.1 --port 8101
```
Scripts: `pc/scripts/start-Lenswright.sh`, `start-Lenswright-autostart.ps1`,
`install-Lenswright-service.ps1` (NSSM `OdysseusDiffusion`), systemd unit.
The PS1 finds Python with fastapi/uvicorn/onnxruntime (prefers `pc/.venv`),
falls back to 8102 if busy, opens WebUI unless `-NoBrowser`.

PC stop (legacy desktop build):
```powershell
powershell -ExecutionPolicy Bypass -File pc\scripts\Stop-Lenswright.ps1 -Port 8101
# or: Stop-Service OdysseusDiffusion; kill PID from Get-NetTCPConnection -LocalPort 8101 -State Listen
```
Verify:
```powershell
Invoke-RestMethod http://127.0.0.1:8101/health
```
`/health`: status, device, onnx_provider, busy, queue, in_flight, current_model,
loading, audio_model. `/healthz` is the ASR probe. A long single-worker inference
can block health checks; check the process before assuming a crash.

Android:
```powershell
cd android; .\gradlew.bat :app:assembleDebug
adb install -r app/build/outputs/apk/debug/app-debug.apk
adb shell am start -n eu.odysseus.diffusion/.MainActivity
adb shell am start -n eu.odysseus.diffusion/.MainActivity --ez start_server true
adb forward tcp:8101 tcp:8101
```
Foreground Ktor service survives backgrounding. Stop: STOP in Server tab or
`adb shell am force-stop eu.odysseus.diffusion`. Logs: `adb logcat` filters
`LcmOnnxEngine`, `RealEsrganNcnn`, `realesrgan_jni`.

## 3. Endpoints

Base `http://<host>:8101`; images/audio return base64 JSON; long jobs add
`request_id` + `outputs`.

### 3.1 Images

| Endpoint | Request | Notes |
|---|---|---|
| `POST /v1/images/generations` | JSON | `prompt`, `negative_prompt`, `guidance` (1.0 LCM, >1 CFG), `size` WxH, `quality`, `steps`, `n` 1–4, `model`. Square canvas clamps 256–512. |
| `POST /v1/images/edits` | multipart | `image`, `prompt`, `model`, `n`, `size`, `quality`, `strength` |
| `POST /v1/images/inpaint` | JSON | `image`, `mask`, `prompt`, `strength`, `mode=add\|remove\|color`, `color`, `steps`. Black mask untouched, white repainted; `color` = HSV recolor. |
| `POST /v1/images/outpaint` | JSON | `image`, `prompt`, `margin` or edges, `strength`, `steps`; caps 2048 px/side, 4 MP |
| `POST /v1/images/harmonize` | JSON | `image`, optional `mask`, `prompt`, `strength`; CPU color match + feather |
| `POST /v1/images/colorize` | JSON | models: `deoldify-artistic` default, `ddcolor-full`, `ddcolor-artistic` |
| `POST /v1/images/restore` | JSON | Z-Image first, SDXL fallback ≤0.35; 503 if none |
| `POST /v1/images/upscale` | JSON | `image`, `scale` 2/3/4, `model` (`RealESRGAN_x4v3`, `swinir-realsr-x4`, `z-image-turbo`) |
| `POST /v1/videos/upscale` | multipart | `file`, `scale`, `model`, `fps`, `prompt`, `strength`; ≤900 frames (Z-Image ≤24) |
| `POST /v1/batch` | JSON | `jobs[]`; poll/cancel `GET|POST /v1/batch/{id}` |

```bash
curl -s http://127.0.0.1:8101/v1/images/generations -H 'Content-Type: application/json' \
 -d '{"prompt":"a red cube","size":"512x512","model":"lcm-dreamshaper-int8-onnx"}'
```

### 3.2 Vision/OCR/documents

| Endpoint | Notes |
|---|---|
| `POST /v1/images/ocr` | multipart `file`, `model`, `language`, `task=ocr\|describe`; PC models: nemotron-ocr-0, granite-docling-258m, qwen3-vl-2b, ovis-ocr2, glm-ocr, paddleocr-vl-1.6, lightonocr-2-1b, qianfan-ocr; Android: xiaomi-ocr-0 |
| `POST /v1/images/caption` | VLM; 503 without weights |
| `POST /v1/chat/completions` | OpenAI shape; text or image_url data URI |
| `POST /v1/documents/extract` | txt/md/csv, DOCX, PDF, images |

Qwen-VL gotcha: use `apply_chat_template(tokenize=True, return_dict=True)` with
the image in message content; a bare prompt yields no image tokens.

### 3.3 Audio/realtime

| Endpoint | Notes |
|---|---|
| `POST /v1/audio/transcriptions` | multipart `file`/`url`, `model`, `language`, `device`; PC faster-whisper or proxy; Android whisper.cpp |
| `POST /v1/audio/translations` | → English |
| `POST /v1/audio/transcribe-batch` | batch ASR |
| `POST /v1/audio/speech` | `text`, `voice`, `language`, `format`; PC Supertonic 3 + KittenTTS; Android system TTS |
| `GET /v1/audio/voices` | voices |
| WS `/v1/realtime` | `session.update`, `input_audio_buffer.append` (base64 PCM16), `commit`, `clear`, `finish`; 24→16 kHz; no partial deltas |

### 3.4 FFmpeg

`GET /v1/ffmpeg/presets` (video/audio/image). Ops:
`POST /v1/ffmpeg/{convert-video|convert-audio|convert-image|extract-audio|trim|compress|info|run}`.
Android returns 503 for FLAC/Opus, AVIF, VP9/WebM, video re-encode.

### 3.5 Models/jobs/outputs/settings

| Endpoint | Purpose |
|---|---|
| `GET /v1/models`, `/v1/models/catalog` | list/catalog with install state, license |
| `POST /v1/models/install|uninstall|cancel|add|delete` | management; path-guarded |
| `GET /v1/models/progress|status|verify/{id}` | progress/state/verify |
| `GET|POST /v1/jobs`, `/v1/jobs/{rid}`, `/cancel` | long jobs |
| `GET /v1/outputs`, `/v1/outputs/{rel}`, `DELETE`, `POST /v1/outputs/open` | artifacts; traversal refused |
| `GET /v1/settings` | version, port, models_dir, engines |
| `GET|PUT /v1/settings/secrets`, `POST /test/{hf,llm}` | masked secrets |
| `GET /v1/update/check`, `POST /v1/update/apply` | PC update (restart) |

## 4. Models

PC image (default `DreamShaper_8`): AbsoluteReality_1.8, AnimagineXL_3.1,
JuggernautXL_v9, SDXL_Turbo, NoobAI-XL-Vpred, amazing-logos-v3. SD/SDXL need
torch+diffusers; else ONNX LCM runs.
Catalog IDs: upscale/restore (`RealESRGAN_x4v3`, `swinir-realsr-x4`,
`z-image-turbo`, `z-image-turbo-fp8`, `ddcolor-full`, `ddcolor-artistic`,
`deoldify-artistic`, `flux-kontext-dev[-fp8]`), OCR (8 above), ASR (whisper,
cohere-transcribe, granite-speech, parakeet, nb-whisper, ivrit-whisper),
TTS (`supertonic-3-tts-int8`, `KittenML/kitten-tts-mini-0.8`).
Android typical: whisper-large-v3-turbo-q5_0, lcm-dreamshaper-int8-onnx,
realesrgan-x4plus-ncnn, smolvlm2-500m-gguf, xiaomi-ocr-0, deoldify/ddcolor.
Missing model → install first; never claim success.

## 5. Env vars

`Lenswright_API_TOKEN` (bearer auth), `Lenswright_ONNX_PROVIDER` (`cpu`|auto),
`Lenswright_ASR_MODEL`, `Lenswright_ASR_ENGINE`, `WHISPER_DEVICE`,
`UNIFIED_WHISPER_URL`, `UNIFIED_IDLE_UNLOAD_SECONDS` (900),
`UNIFIED_NO_ENGINE` (disables VLM/caption/chat), `Lenswright_OCR_DEVICE`,
`Lenswright_NEMOTRON_DEVICE`, `Lenswright_RESTORE_ENGINE|MODEL`,
`Lenswright_UPSCALE_ENGINE`, `Lenswright_SWINIR_MAX_SIDE`,
`Lenswright_ZIMAGE_*`, `HF_TOKEN`, `Lenswright_LLM_*`,
`Lenswright_PROMPT_<OP>`, provider keys. Secrets live in
`pc/settings.local.json` (git-ignored), masked via `/v1/settings/secrets`.
Safety checker ON by default; disable only with `--disable-safety-checker`.

## 6. 503s, legacy 200s, gotchas

503: `face-restore` always; missing model/weights with `hint`; `UNIFIED_NO_ENGINE`;
video without ffmpeg; RAM/VRAM refusal; resident gate busy (retry_after 30).
Legacy 200 fallbacks: generations/edits may return 64×64 placeholder
(`engine:"placeholder"`); inpaint/harmonize may echo input (`engine:"echo"`);
transcriptions may return `"[unified stub…]"` (`engine:"stub"`); translations
delegates to transcriptions and returns text only. Inspect `engine`, dimensions,
and text before claiming success.

Gotchas: one worker blocks health; model switching may crash some GPUs
(`Lenswright_OCR_DEVICE=cuda` helps); driver resets look like
`torch_cpu.dll` crashes; Android sizes must be multiples of 64 (256–512);
Android upscale cap 1536 px; Android releases engines ~45 s idle, PC ~10 min.

## 7. Clients

```python
import os
from openai import OpenAI
client = OpenAI(
    base_url="http://<host>:8101/v1",
    api_key=os.environ.get("LENSWRIGHT_API_TOKEN", "not-needed"),
)
client.images.generate(model="lcm-dreamshaper-int8-onnx", prompt="a red cube", size="512x512")
```
Cindy → `/v1/realtime`; Odysseus → `/v1/audio/transcriptions`; OpenAI SDK → `/v1/*`.
Claude Code/Codex voice cannot use custom ASR.

## 8. Verify

1. `/health` 200 with `status:"ok"`.
2. `/v1/models` shows needed model installed.
3. Run one real request; inspect output (text, PNG size, engine name).
4. Confirm output file exists when needed.
5. Android via ADB: `adb forward tcp:8101 tcp:8101`, same checks.
6. Tests: `cd android && .\gradlew.bat test connectedAndroidTest`; the PC suite
   (`cd pc && python -m pytest -q`) is legacy.

Keep the shared API contract, English-only text and honest errors. Treat the
Android app as the maintained product and the PC build as legacy. Update
`docs/CHECKLIST.md` after changes.