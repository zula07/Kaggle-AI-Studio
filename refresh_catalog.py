"""Refresh model metadata without downloading weights. Run manually from the repo root."""
import concurrent.futures, json, requests, time
from pathlib import Path

repos = []
def add(prefix, names):
    repos.extend(prefix + name for name in names.split())

add("Qwen/Qwen2.5-", "0.5B-Instruct 1.5B-Instruct 3B-Instruct 7B-Instruct 14B-Instruct 32B-Instruct")
add("Qwen/Qwen2.5-Coder-", "0.5B-Instruct 1.5B-Instruct 3B-Instruct 7B-Instruct 14B-Instruct 32B-Instruct")
add("Qwen/Qwen3-", "0.6B 1.7B 4B 8B 14B 30B-A3B 32B 4B-Instruct-2507 4B-Thinking-2507 30B-A3B-Instruct-2507 30B-A3B-Thinking-2507 Coder-30B-A3B-Instruct")
add("Qwen/Qwen3.5-", "0.8B 2B 4B 9B 27B 35B-A3B")
add("Qwen/","Qwen4-35B-A3B QwQ-32B Qwen3.6-27B Qwen3.6-35B-A3B")
add("deepseek-ai/DeepSeek-R1-Distill-","Qwen-1.5B Qwen-7B Qwen-14B Qwen-32B Llama-8B")
add("deepseek-ai/","DeepSeek-R1-0528-Qwen3-8B deepseek-coder-1.3b-instruct deepseek-coder-6.7b-instruct")
add("microsoft/","Phi-3-mini-4k-instruct Phi-3-mini-128k-instruct Phi-3.5-mini-instruct Phi-4-mini-instruct phi-4 Phi-4-mini-reasoning Phi-4-reasoning")
add("mistralai/","Mistral-7B-Instruct-v0.3 Mistral-Nemo-Instruct-2407 Ministral-8B-Instruct-2410 Mistral-Small-24B-Instruct-2501")
add("HuggingFaceTB/","SmolLM2-135M-Instruct SmolLM2-360M-Instruct SmolLM2-1.7B-Instruct SmolLM3-3B")
add("ibm-granite/","granite-3.3-2b-instruct granite-3.3-8b-instruct granite-3.2-2b-instruct granite-3.2-8b-instruct granite-4.0-h-micro granite-4.0-h-tiny")
add("allenai/","OLMo-2-0425-1B-Instruct OLMo-2-1124-7B-Instruct Olmo-3-7B-Instruct")
add("nvidia/","Llama-3.1-Nemotron-Nano-8B-v1 Nemotron-Mini-4B-Instruct")
add("google/","gemma-3-270m-it gemma-3-1b-it gemma-3-4b-it gemma-3-12b-it gemma-3-27b-it gemma-4-E2B-it gemma-4-E4B-it gemma-4-26B-A4B-it gemma-4-31B-it")
add("meta-llama/","Llama-3.2-1B-Instruct Llama-3.2-3B-Instruct Llama-3.1-8B-Instruct")
add("","TinyLlama/TinyLlama-1.1B-Chat-v1.0 01-ai/Yi-1.5-6B-Chat 01-ai/Yi-1.5-9B-Chat NousResearch/Hermes-3-Llama-3.1-8B OpenCoder-llm/OpenCoder-1.5B-Instruct OpenCoder-llm/OpenCoder-8B-Instruct")
media={
"Wan-AI/Wan2.1-T2V-1.3B-Diffusers":"video",
"Wan-AI/Wan2.2-TI2V-5B-Diffusers":"video",
"THUDM/CogVideoX-2b":"video","THUDM/CogVideoX-5b":"video",
"genmo/mochi-1-preview":"video","Lightricks/LTX-Video":"video",
"stabilityai/stable-diffusion-xl-base-1.0":"image","stable-diffusion-v1-5/stable-diffusion-v1-5":"image",
"stabilityai/sdxl-turbo":"image","stabilityai/sd-turbo":"image",
"playgroundai/playground-v2.5-1024px-aesthetic":"image","segmind/SSD-1B":"image",
"black-forest-labs/FLUX.1-schnell":"image","Tongyi-MAI/Z-Image-Turbo":"image",
"PixArt-alpha/PixArt-XL-2-1024-MS":"image","PixArt-alpha/PixArt-Sigma-XL-2-1024-MS":"image",
}
def read(repo):
    kind=media.get(repo,"text")
    filename="config.json" if kind=="text" else "model_index.json"
    try:
        r=requests.get(f"https://huggingface.co/{repo}/raw/main/{filename}",timeout=14)
        r.raise_for_status()
        d=r.json()
        if kind!="text":
            return dict(repo=repo,kind=kind,arch=d["_class_name"])
        cfg=d.get("text_config",d)
        cap=cfg.get("max_position_embeddings")
        arch=d["architectures"][0]
        yarn=(repo.startswith("Qwen/Qwen3-") and cap in (32768,40960)) or repo in ["Qwen/Qwen2.5-7B-Instruct","Qwen/Qwen2.5-14B-Instruct","Qwen/Qwen2.5-32B-Instruct","Qwen/Qwen2.5-Coder-7B-Instruct","Qwen/Qwen2.5-Coder-14B-Instruct","Qwen/Qwen2.5-Coder-32B-Instruct"]
        parser="qwen4" if "Qwen4" in repo else "qwen3_coder" if "Qwen3-Coder" in repo or "Qwen3." in repo else "hermes" if repo.startswith("Qwen/Qwen") and "Thinking" not in repo else ""
        return dict(repo=repo,kind=kind,arch=arch,cap=cap,yarn=yarn,parser=parser)
    except Exception as e:
        print("SKIP",repo,str(e)[:35])
with concurrent.futures.ThreadPoolExecutor(5) as pool:
    results=list(filter(None,pool.map(read,repos+list(media))))
if len(results)<40: raise RuntimeError("Check Hugging Face access")
Path("engine/catalog.json").write_text(json.dumps(results,indent=2)+"\n")
print(len(results))
