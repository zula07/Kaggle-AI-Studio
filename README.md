# Kaggle AI Studio

A Windows desktop app for starting private Kaggle GPU and TPU jobs, chatting with a model, optionally connecting Claude Code, and submitting text-to-video or text-to-image jobs. The Turkish and English interface includes hardware selection, model settings, usage statistics and live logs.

**Experimental preview · Windows x64 · MIT**
This is an independent project. It is unaffiliated with Kaggle, Anthropic, Alibaba or Cloudflare.

[**Download Kaggle AI Studio v0.3.0 for Windows x64**](https://github.com/zula07/Kaggle-AI-Studio/releases/download/v0.3.0/KaggleAIStudio-0.3.exe) · [Release notes](https://github.com/zula07/Kaggle-AI-Studio/releases/tag/v0.3.0)

![Kaggle AI Studio in English showing Wan 2.2 text-to-video settings on an NVIDIA L4](docs/images/studio-en.jpg)

<details>
<summary>Türkçe arayüzü göster</summary>

![Kaggle AI Studio Türkçe arayüzünde Wan 2.2 video üretim ayarları](docs/images/studio-tr.jpg)

</details>

## Interface language / Arayüz dili

**English** · Select **English** in the top-right menu. The interface switches immediately, including Studio status messages and validation errors. The app remembers your choice for the next launch. Switching languages keeps your session, inputs and model settings intact. Your prompts, model replies and external service messages keep their original language.

**Türkçe** · Sağ üstteki menüden **Türkçe** veya **English** seçin. Arayüz, uygulama durumları ve doğrulama hataları anında seçtiğiniz dilde görünür. İlk açılışta Türkçe kullanılır. Uygulama dil tercihinizi hatırlar. Dil değişikliği oturumu, model ayarlarını, yazdığınız metinleri ve model yanıtlarını değiştirmez.

## What works today

- A single executable bundles a Rust desktop shell, a WebView2 interface and a Python worker with the Kaggle client. End users do not need Python, Rust or a local GPU.
- Choose a GPU or TPU, a model, a context length and an optional tool parser. The app generates a fresh private Kaggle script and requests the selected accelerator.
- View weekly usage when the Kaggle quota endpoint is available. Track the job from the app or open its Kaggle page.
- Chat inside Studio, set a system instruction, limit response length and clear conversation history. Optionally launch an installed copy of Claude Code with session-specific settings.
- Save the API token with Windows DPAPI and reuse launch settings for one-click starts.

Local tests cover job generation, secret exclusion from uploaded scripts, Windows token encryption, authenticated loopback requests, a simulated streaming response and the desktop startup handshake. **A live GPU or TPU inference run has not yet been verified.** The app checks for a model response over the bridge before enabling chat. Successful chat does not establish tool-calling compatibility.

## Quick start

1. Get `KaggleAIStudio.exe` from a trusted release or build it below. This preview is unsigned. Windows needs the [WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/).
2. In [Kaggle settings](https://www.kaggle.com/settings/api), generate an API token beginning with `KGAT_`. Your account needs internet access, accelerator access and available quota. Complete any required Kaggle verification.
3. Open the EXE, paste the token into **API tokeni** and choose **Doğrula** (Verify). Enable **Bu bilgisayarda hatırla** (Remember on this PC) to save it for this Windows user. **Unut** (Forget) removes the saved copy.
4. Start with a small public model such as `Qwen/Qwen2.5-1.5B-Instruct`. Select an available accelerator and click **Oturumu başlat** (start session). Studio handles the upload and remote dependency installation. Later starts can reuse the saved settings.
5. Follow **Canlı günlük** (live log). **Sırada** means the job is queued. Wait for **Model hazır** before using **Sohbet** (chat). Press Enter to send and Shift+Enter for a new line.
6. To finish, click **Oturumu durdur** and check the linked Kaggle page. **Beklemeyi bırak** stops local monitoring during setup. Cancel the remote job on Kaggle if it is still queued or running.

Each start creates a new private script and requests up to two hours of compute. Scripts remain in your Kaggle account. Downloads and installation repeat on new jobs. The client requests shutdown after about 14 idle minutes. The remote bridge exits after about 15 minutes without authenticated traffic once started. Closing the app, losing internet or encountering an error can leave a job running. Always check your Kaggle dashboard before retrying.

## Model library

The [catalog with links to model cards](MODELS.md) contains 76 language models, 5 video models and 9 image models. These are **candidates** identified from public repository configuration files. Access to a config file does not guarantee access to all weights, architecture support or sufficient GPU, TPU, RAM and disk capacity.

Choose **Görev** (task), filter by model name and select a preset. For additional language models, **HF ara** sends your search query to the public Hugging Face API and adds up to 50 matching candidates. You can also enter a custom repository ID. Online results are unverified. Use public, ungated models supported by vLLM without custom remote code. Review each model license.

### Chat and code

- **Accelerators** include T4 × 2, L4, TPU v5e-8 and TPU v6e-8. A request can be rejected by the scheduler. A maximum batch session error means an existing job may need to finish or be stopped from Kaggle.
- **Context** ranges from 2K to 128K. 64K is 65,536 tokens and 128K is 131,072. Studio disables lengths above the catalog configuration unless the preset specifies YaRN. Selected Qwen2.5 and Qwen3 presets use [YaRN scaling](https://huggingface.co/Qwen/Qwen3-8B) at 64K or 128K. Longer contexts increase KV cache requirements. Try Qwen3-4B-Instruct-2507 for a natively long context. Start small and increase only after successful inference.
- **Tools** depend on model templates and parsers. Custom models can disable tool parsing or select hermes, qwen4 or qwen3_coder.
- **Chat** supports a system instruction and a response length limit in **Sohbet ayarları**. The worker sends up to 12 previous messages with the new prompt.

[Qwen4 35B A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) and Qwen4 Max are separate models. Studio does not call a paid Max endpoint. The 35B preset is experimental on TPU and blocked for the listed GPU profiles.

### Video and images

Select **Metinden video** or **Metinden görsel**, pick an NVIDIA GPU, enter a prompt under **Üretim** and adjust size, steps, seed and video frame count. Check the accelerator before submitting. The UI switches from TPU to a GPU for media. Try a short clip with [Wan 2.1 1.3B](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers) first. [Wan 2.2 5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers) is a heavier experimental option. Only text input is supported here.

The prompt is stored in the private Kaggle script. Avoid sensitive data. Media jobs use Diffusers and CPU offload with a single GPU, even if two are allocated. No chat tunnel is started. After completion the client attempts to download the MP4 or PNG into `%LOCALAPPDATA%\KaggleAIStudio\Outputs`. Choose **Çıktı klasörünü aç** or use the Kaggle Output page if monitoring was interrupted. Media jobs run once and do not use the chat idle timer. Some pipelines may exceed the machine's memory or time limit.

## Claude Code

Install Claude Code separately. Choose **Hazır olunca Claude Code'u aç** for automatic launch, or click **Claude Code** once connected. Studio launches a separate process in `%LOCALAPPDATA%\KaggleAIStudio\Workspace`. It supplies a loopback Messages endpoint and temporary credentials to that process. Existing global model settings are left unchanged. Review tool permissions before granting file access. Code and tool results sent to the model are processed remotely.

## Architecture and privacy

```text
Windows                                            Kaggle
Rust + WebView2  <->  bundled Python worker  --->  private script
Chat / Claude Code -> loopback gateway      <-->  encrypted bridge -> vLLM
```

- The Rust host extracts a temporary worker at launch. The worker uses the [Kaggle CLI library](https://github.com/Kaggle/kaggle-cli) for authentication, job submission, quota and logs.
- The chat script receives launch parameters and an ephemeral public key. It installs uv and vLLM or vllm-tpu, downloads weights and checks the accelerator. Remote dependencies are resolved at runtime and may change.
- A temporary Cloudflare Quick Tunnel carries encrypted requests to a restricted bridge. The remote script checks the cloudflared binary against the SHA-256 digest from its GitHub release. X25519, HKDF and Fernet protect payloads. The model endpoint binds to loopback. This design has not been independently audited.
- Kaggle processes prompts in plaintext. Third parties can observe connection metadata. Avoid sensitive data, inspect the source and follow provider terms and model licenses. Network restrictions may block tunnels. Studio does not bypass those restrictions.
- The language preference (`language.txt`), non-secret configuration and optional DPAPI-protected credentials live under `%LOCALAPPDATA%\KaggleAIStudio`. Other processes running as your Windows user may be able to decrypt saved credentials. Studio keeps chat history in memory. External clients and providers have their own retention policies.

## Build and test

Use Windows x64 with Visual Studio C++ Build Tools, a Windows SDK, stable Rust MSVC, Python 3.13 with the Python launcher, and WebView2. Run from the repository root in PowerShell.

```powershell
.\build.ps1
.\.venv\Scripts\python.exe -X utf8 engine\test_local.py
Start-Process .\dist\KaggleAIStudio.exe -ArgumentList '--smoke' -Wait -PassThru
```

The build installs pinned Python packages in a virtual environment, freezes the worker with PyInstaller and embeds it in the Rust executable. Distribute **dist/KaggleAIStudio.exe**. The smoke test starts a hidden window and exits after the worker and UI exchange startup messages and check switching between Turkish and English, preserving inputs, media settings and long-context controls. It requires no token or accelerator quota.

## Troubleshooting

- **Queued for a long time** — Check available quota and the linked job. Starting duplicates may consume more quota.
- **Installation or memory error** — Inspect the Kaggle log, reduce context or try a smaller model. Check [vLLM TPU support](https://docs.vllm.ai/projects/tpu/en/latest/) for the architecture.
- **Bridge unavailable** — Verify that outbound access is allowed and both the model and tunnel started. Stop the remote job if you cannot connect.
- **Chat works but tools fail** — Verify the tool parser, model template and context budget. Claude Code may need a larger context.

## Contributing

Include the Studio version, accelerator, model ID and redacted error details in issues. Never include credentials, tunnel URLs, private notebook links, prompts or source code you cannot share. See [LICENSE](LICENSE) for the application license. Third-party software and model weights retain their respective licenses.
