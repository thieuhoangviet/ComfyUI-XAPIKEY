# ComfyUI-XAPIKEY — Unified LLM Prompt Enhancer, 4K Image & XVoice Studio TTS Nodes

[![Live Catalog Sync](https://github.com/thieuhoangviet/ComfyUI-XAPIKEY/actions/workflows/sync-live-catalog.yml/badge.svg)](https://github.com/thieuhoangviet/ComfyUI-XAPIKEY/actions/workflows/sync-live-catalog.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Gateway](https://img.shields.io/badge/Gateway-x--apikey.com-0ea5e9)](https://x-apikey.com)

**English** | [Tiếng Việt](#tiếng-việt)

Production ComfyUI custom nodes for **[X-APIKEY (`x-apikey.com`)](https://x-apikey.com)** — unify OpenAI-compatible LLM prompt engineering, native 4K image synthesis, XVoice Studio text-to-speech (`MP3` narration for talking-head & lipsync graphs), and real-time VND/USD rate inspection inside one ComfyUI graph using **a single self-serve Pay-As-You-Go API key**.

- **Transparent Self-Serve Billing:** Pay-As-You-Go starting from **`~$1 USD`** (**`1 credit = 1,000 VND`**), zero monthly subscription lock-in, and **100% automatic refund on upstream errors**.
- **Dynamic Live Model Dropdowns:** Automatically loads active chat and 4K image models from `https://x-apikey.com/api/pricing` with short TTL caching and instant offline fallback to `catalog/live_snapshot.json` (ComfyUI boots smoothly offline without UI freezes).
- **ComfyUI-Manager & Comfy Registry Ready:** Ships standard `NODE_CLASS_MAPPINGS`, `pyproject.toml` (`[tool.comfy]`), and lightweight dependencies (`Pillow`, `numpy`).

---

## Included Custom Nodes (`CATEGORY = "X-APIKEY"`)

| Node Class | Display Name | Inputs | Outputs | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| `XApiKeyChatLLM` | **X-APIKEY LLM Prompt & Enhancer** | `prompt`, `model` (live active chat models, default `deepseek-v4.1-flash-1017`), `system_prompt`, `temperature`, `max_tokens`, optional `api_key` | `(STRING,)` | Generates or expands prompts via `POST https://api.x-apikey.com/v1/chat/completions`; connects directly to `CLIPTextEncode`, `XApiKeyImage4K`, or `XApiKeyXVoiceTTS`. |
| `XApiKeyImage4K` | **X-APIKEY 4K Image Generator** | `prompt`, `model` (`gpt-2.6-flare-4k`, `gpt-2.6-sunburst-4k`, `gpt-2.6-flare`, `gpt-2.6-sunburst`), `size` (up to `3840x2160` / `4096x4096`), `n`, optional `api_key` | `(IMAGE,)` | Calls `POST https://api.x-apikey.com/v1/images/generations` and decodes output into a native ComfyUI `IMAGE` tensor `[B, H, W, 3]` (`float32` in `[0..1]`). |
| `XApiKeyXVoiceTTS` | **X-APIKEY XVoice Studio TTS** | `text`, `voice` (e.g. `adam`), `filename_prefix`, optional `api_key`, `output_dir` | `(audio_path, duration_or_bytes_info)` | Synthesizes studio narration via `POST https://x-apikey.com/api/xvoice/tts`, writes `.mp3` to ComfyUI's `output/` directory, and returns file path + metadata JSON for talking-head/lipsync video nodes. |
| `XApiKeyLiveCatalogInfo` | **X-APIKEY Live Models & Rates Inspector** | `refresh_live`, `category_filter` | `(summary_text, catalog_json)` | Queries live `/api/pricing`, `/api/status`, and `/api/xvoice/capabilities` inside ComfyUI without requiring an API key. |

---

## Installation

### Option 1: ComfyUI-Manager (Recommended)
1. Open **ComfyUI-Manager** inside ComfyUI.
2. Search for **`ComfyUI-XAPIKEY`** (or install via Git URL `https://github.com/thieuhoangviet/ComfyUI-XAPIKEY.git`).
3. Restart ComfyUI.

### Option 2: Manual `git clone`
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/thieuhoangviet/ComfyUI-XAPIKEY.git
pip install -r ComfyUI-XAPIKEY/requirements.txt
```

### Option 3: Comfy CLI
```bash
comfy node registry-install comfyui-xapikey
```

---

## Authentication (`XAPIKEY_API_KEY`)

1. Create an account and top up self-serve Pay-As-You-Go balance starting from **`~$1 USD`** (`1 credit = 1,000 VND`) at **[https://x-apikey.com](https://x-apikey.com)**.
2. Set the environment variable before launching ComfyUI (recommended so keys are never saved inside shared workflow `.json` files):

```bash
# Linux / macOS
export XAPIKEY_API_KEY="your-api-key-here"

# Windows PowerShell
$env:XAPIKEY_API_KEY="your-api-key-here"
```

*(Alternatively, paste your key into the optional `api_key` field on individual nodes.)*

---

## Example Workflow

Drag and drop [`examples/workflow_prompt_to_4k_and_voice.json`](examples/workflow_prompt_to_4k_and_voice.json) directly onto your ComfyUI canvas:
1. **`XApiKeyChatLLM`** turns a short scene concept into a rich visual prompt using `deepseek-v4.1-flash-1017`.
2. **`XApiKeyImage4K`** renders a 4K image (`gpt-2.6-flare-4k`) and passes the `IMAGE` tensor directly to `SaveImage`.
3. **`XApiKeyXVoiceTTS`** synthesizes matching MP3 voiceover narration into ComfyUI's `output/` folder for video assembly.

---

## Live Model & Pricing Catalog (Auto-Synced Every 6 Hours)

> Automatically updated every 6 hours by [`.github/workflows/sync-live-catalog.yml`](.github/workflows/sync-live-catalog.yml) directly from `https://x-apikey.com` JSON endpoints.

<!-- LIVE_XAPIKEY_CATALOG_START -->
**Live Sync (UTC):** `2026-12-09T01:28:12Z` · **Gateway Base URL:** `https://api.x-apikey.com/v1`  
**Billing Policy:** Self-serve Pay-As-You-Go starting from ~$1 USD (1 credit = 1,000 VND), no monthly lock-in, 100% auto-refund on upstream failure.  
**Exchange Reference:** `1 credit = 1,000 VND` · `1 USD ≈ 26,000 VND`

### Active Token-Metered Models (Chat / Embedding / Decision)

| Model ID | Category | Vendor | Context | Input ($/1M) | Output ($/1M) | Cache Read ($/1M) | Input (VND/1M) | Output (VND/1M) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `deepseek-v4.1-flash-1017` | chat | DeepSeek | 1,048,576 | $0.0144 | $0.0576 | $0.0048 | 374 | 1,498 |
| `glm-5.3-flash` | chat | Zhipu | 1,048,576 | $0.0194 | $0.0972 | $0.0097 | 505 | 2,527 |
| `gpt-6-astra` | chat | OpenAI | 1,048,576 | $0.2700 | $1.3500 | $0.0675 | 7,020 | 35,100 |
| `gpt-6-luna` | chat | OpenAI | 1,048,576 | $0.0150 | $0.0750 | $0.0038 | 390 | 1,950 |
| `gpt-6.1-sol` | chat | OpenAI | 1,048,576 | $0.0900 | $0.4500 | $0.0225 | 2,340 | 11,700 |
| `gpt-6.1-terra` | chat | OpenAI | 1,048,576 | $0.0450 | $0.2250 | $0.0113 | 1,170 | 5,850 |
| `gpt-6.2-astra` | chat | OpenAI | 1,048,576 | $0.2250 | $1.1250 | $0.0563 | 5,850 | 29,250 |
| `gpt-6.2-sol` | chat | OpenAI | 1,048,576 | $0.0900 | $0.4500 | $0.0225 | 2,340 | 11,700 |
| `hy4-flash` | chat | Tencent | 1,048,576 | $0.0150 | $0.0900 | $0.0060 | 390 | 2,340 |
| `jev-1.13` | decision | Jev | 64,000 | $0.0420 | $0.0000 | $0.0000 | 1,092 | 0 |
| `jev-1.14` | decision | Jev | 64,000 | $0.0420 | $0.0000 | $0.0000 | 1,092 | 0 |
| `minimax-m3.1-flash` | chat | MiniMax | 1,048,576 | $0.0180 | $0.0900 | $0.0090 | 468 | 2,340 |
| `qwen3.8-flash` | chat | Alibaba | 1,048,576 | $0.0174 | $0.0870 | $0.0087 | 452 | 2,262 |
| `text-embedding-3-large` | embedding | OpenAI | 8,192 | $0.1000 | $0.0000 | $0.0000 | 2,600 | 0 |
| `text-embedding-3-small` | embedding | OpenAI | 8,192 | $0.0130 | $0.0000 | $0.0000 | 338 | 0 |

### Active Per-Request Image Models

| Model ID | Vendor | 4K | Price ($/req) | Price (VND/req) |
| :--- | :--- | :---: | ---: | ---: |
| `gpt-2.6-flare` | OpenAI | Standard | $0.0035 | 90 |
| `gpt-2.6-flare-4k` | OpenAI | Yes | $0.0073 | 190 |
| `gpt-2.6-sunburst` | OpenAI | Standard | $0.0042 | 110 |
| `gpt-2.6-sunburst-4k` | OpenAI | Yes | $0.0081 | 210 |

### Unified Multimodal Capabilities

- **Total Active Models:** `19` (Recommended low-cost chat: `deepseek-v4.1-flash-1017`, 4K image: `gpt-2.6-flare-4k`)
- **XVoice Studio (`studio` tier):** `6.32 VND/credit` at `https://x-apikey.com/api/xvoice/tts` — enabled: `dialogue`, `dubbing`, `history`, `isolator`, `ivc`, `pronunciation_dictionaries`, `sfx`, `sts`, `stt`, `stt_realtime`, `tts`, `voice_changer`, `voice_design`, `voices`
- **ComfyUI Cloud Proxy:** `https://api.x-apikey.com/v1/xcomfy` (`0` workflow bundles)
- **Digital Storefront:** `879` active SKUs across `37` categories
<!-- LIVE_XAPIKEY_CATALOG_END -->

---

## Tiếng Việt

**ComfyUI-XAPIKEY** là bộ Custom Nodes chính thức tích hợp cổng AI đa phương thức **[X-APIKEY (`x-apikey.com`)](https://x-apikey.com)** vào **ComfyUI**, cho phép kết hợp mở rộng prompt bằng LLM, tạo ảnh chuẩn 4K gốc, và tổng hợp giọng đọc **XVoice Studio TTS** chỉ với **một API key duy nhất**:

- **Cơ chế thanh toán minh bạch:** Tự phục vụ trả theo mức sử dụng thực tế (**Self-serve Pay-As-You-Go**) nạp linh hoạt từ **`~$1 USD`** (**`1 credit = 1,000 VND`**), không ràng buộc gói thuê bao tháng cố định, hoàn tiền tự động 100% nếu phát sinh lỗi từ phía upstream.
- **Tự động đồng bộ danh sách model live:** Dropdown `model` trên các node tự nạp danh sách chat model và image model đang hoạt động từ `https://x-apikey.com/api/pricing`, kèm cache TTL ngắn và fallback tức thì sang `catalog/live_snapshot.json` giúp ComfyUI khởi động mượt mà ngay cả khi máy ngoại tuyến.
- **4 Custom Nodes thực chiến:**
  1. `XApiKeyChatLLM` (*X-APIKEY LLM Prompt & Enhancer*): Viết & nâng cấp prompt tự động (mặc định `deepseek-v4.1-flash-1017`), nối thẳng đầu ra `STRING` vào `CLIPTextEncode`, node tạo ảnh hoặc TTS.
  2. `XApiKeyImage4K` (*X-APIKEY 4K Image Generator*): Sinh ảnh chuẩn 4K (`gpt-2.6-flare-4k`, `gpt-2.6-sunburst-4k`...) và trả về tensor `IMAGE` `[B, H, W, 3]` chuẩn ComfyUI.
  3. `XApiKeyXVoiceTTS` (*X-APIKEY XVoice Studio TTS*): Tổng hợp giọng đọc MP3 qua `https://x-apikey.com/api/xvoice/tts`, lưu vào thư mục `output/` để ghép trực tiếp vào workflow dựng video talking-head / lipsync.
  4. `XApiKeyLiveCatalogInfo` (*X-APIKEY Live Models & Rates Inspector*): Kiểm tra tỷ giá `1 credit = 1,000 VND`, bảng giá VND/USD và danh sách model trực tiếp ngay trên canvas ComfyUI.

### Hướng dẫn cài đặt nhanh
1. **Qua ComfyUI-Manager:** Mở *ComfyUI-Manager* -> tìm `ComfyUI-XAPIKEY` hoặc dán URL `https://github.com/thieuhoangviet/ComfyUI-XAPIKEY.git` -> khởi động lại ComfyUI.
2. **Cài thủ công bằng Git:**
   ```bash
   cd ComfyUI/custom_nodes
   git clone https://github.com/thieuhoangviet/ComfyUI-XAPIKEY.git
   pip install -r ComfyUI-XAPIKEY/requirements.txt
   ```
3. **Khai báo khóa API:** Đặt biến môi trường `XAPIKEY_API_KEY` trước khi chạy ComfyUI (hoặc nhập trực tiếp vào ô `api_key` trên node), sau đó kéo file mẫu [`examples/workflow_prompt_to_4k_and_voice.json`](examples/workflow_prompt_to_4k_and_voice.json) vào giao diện ComfyUI để trải nghiệm quy trình khép kín.

---

## License

Released under the [MIT License](LICENSE).
