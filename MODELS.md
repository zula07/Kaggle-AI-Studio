# Model catalog

Public configuration snapshot, 2026-12-17. Presets are experimental. No weights are bundled. Each link opens the publisher's model card. The text limit column reports the configuration, even if it exceeds Studio's 128K maximum.

Run `python refresh_catalog.py` to query the candidate repositories again. Review the JSON diff before rebuilding. Models requiring permission may be omitted. Regenerate this snapshot if you change the catalog.

## Video

| Model | Architecture or pipeline | Configured tokens | YaRN preset |
| --- | --- | ---: | --- |
| [Wan-AI/Wan2.1-T2V-1.3B-Diffusers](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers) | WanPipeline | — | — |
| [Wan-AI/Wan2.2-TI2V-5B-Diffusers](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers) | WanPipeline | — | — |
| [THUDM/CogVideoX-2b](https://huggingface.co/THUDM/CogVideoX-2b) | CogVideoXPipeline | — | — |
| [THUDM/CogVideoX-5b](https://huggingface.co/THUDM/CogVideoX-5b) | CogVideoXPipeline | — | — |
| [Lightricks/LTX-Video](https://huggingface.co/Lightricks/LTX-Video) | LTXPipeline | — | — |

## Image

| Model | Architecture or pipeline | Configured tokens | YaRN preset |
| --- | --- | ---: | --- |
| [stabilityai/stable-diffusion-xl-base-1.0](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0) | StableDiffusionXLPipeline | — | — |
| [stable-diffusion-v1-5/stable-diffusion-v1-5](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5) | StableDiffusionPipeline | — | — |
| [stabilityai/sdxl-turbo](https://huggingface.co/stabilityai/sdxl-turbo) | StableDiffusionXLPipeline | — | — |
| [stabilityai/sd-turbo](https://huggingface.co/stabilityai/sd-turbo) | StableDiffusionPipeline | — | — |
| [playgroundai/playground-v2.5-1024px-aesthetic](https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic) | StableDiffusionXLPipeline | — | — |
| [segmind/SSD-1B](https://huggingface.co/segmind/SSD-1B) | StableDiffusionXLPipeline | — | — |
| [Tongyi-MAI/Z-Image-Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) | ZImagePipeline | — | — |
| [PixArt-alpha/PixArt-XL-2-1024-MS](https://huggingface.co/PixArt-alpha/PixArt-XL-2-1024-MS) | PixArtAlphaPipeline | — | — |
| [PixArt-alpha/PixArt-Sigma-XL-2-1024-MS](https://huggingface.co/PixArt-alpha/PixArt-Sigma-XL-2-1024-MS) | PixArtSigmaPipeline | — | — |

## Language

| Model | Architecture or pipeline | Configured tokens | YaRN preset |
| --- | --- | ---: | --- |
| [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | Qwen2ForCausalLM | 32768 | — |
| [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) | Qwen2ForCausalLM | 32768 | — |
| [Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) | Qwen2ForCausalLM | 32768 | — |
| [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | Qwen2ForCausalLM | 32768 | Yes |
| [Qwen/Qwen2.5-14B-Instruct](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct) | Qwen2ForCausalLM | 32768 | Yes |
| [Qwen/Qwen2.5-32B-Instruct](https://huggingface.co/Qwen/Qwen2.5-32B-Instruct) | Qwen2ForCausalLM | 32768 | Yes |
| [Qwen/Qwen2.5-Coder-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct) | Qwen2ForCausalLM | 32768 | — |
| [Qwen/Qwen2.5-Coder-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct) | Qwen2ForCausalLM | 32768 | — |
| [Qwen/Qwen2.5-Coder-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct) | Qwen2ForCausalLM | 32768 | — |
| [Qwen/Qwen2.5-Coder-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | Qwen2ForCausalLM | 32768 | Yes |
| [Qwen/Qwen2.5-Coder-14B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct) | Qwen2ForCausalLM | 32768 | Yes |
| [Qwen/Qwen2.5-Coder-32B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct) | Qwen2ForCausalLM | 32768 | Yes |
| [Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) | Qwen3ForCausalLM | 40960 | Yes |
| [Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B) | Qwen3ForCausalLM | 40960 | Yes |
| [Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B) | Qwen3ForCausalLM | 40960 | Yes |
| [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) | Qwen3ForCausalLM | 40960 | Yes |
| [Qwen/Qwen3-14B](https://huggingface.co/Qwen/Qwen3-14B) | Qwen3ForCausalLM | 40960 | Yes |
| [Qwen/Qwen3-30B-A3B](https://huggingface.co/Qwen/Qwen3-30B-A3B) | Qwen3MoeForCausalLM | 40960 | Yes |
| [Qwen/Qwen3-32B](https://huggingface.co/Qwen/Qwen3-32B) | Qwen3ForCausalLM | 40960 | Yes |
| [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) | Qwen3ForCausalLM | 262144 | — |
| [Qwen/Qwen3-4B-Thinking-2507](https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507) | Qwen3ForCausalLM | 262144 | — |
| [Qwen/Qwen3-30B-A3B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507) | Qwen3MoeForCausalLM | 262144 | — |
| [Qwen/Qwen3-30B-A3B-Thinking-2507](https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507) | Qwen3MoeForCausalLM | 262144 | — |
| [Qwen/Qwen3-Coder-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct) | Qwen3MoeForCausalLM | 262144 | — |
| [Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B) | Qwen3_5ForConditionalGeneration | 262144 | — |
| [Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) | Qwen3_5ForConditionalGeneration | 262144 | — |
| [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | Qwen3_5ForConditionalGeneration | 262144 | — |
| [Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) | Qwen3_5ForConditionalGeneration | 262144 | — |
| [Qwen/Qwen3.5-27B](https://huggingface.co/Qwen/Qwen3.5-27B) | Qwen3_5ForConditionalGeneration | 262144 | — |
| [Qwen/Qwen3.5-35B-A3B](https://huggingface.co/Qwen/Qwen3.5-35B-A3B) | Qwen3_5MoeForConditionalGeneration | 262144 | — |
| [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Qwen4MoeForConditionalGeneration | 1048576 | — |
| [Qwen/QwQ-32B](https://huggingface.co/Qwen/QwQ-32B) | Qwen2ForCausalLM | 40960 | — |
| [Qwen/Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B) | Qwen3_5ForConditionalGeneration | 262144 | — |
| [Qwen/Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) | Qwen3_5MoeForConditionalGeneration | 262144 | — |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B) | Qwen2ForCausalLM | 131072 | — |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-7B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B) | Qwen2ForCausalLM | 131072 | — |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-14B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B) | Qwen2ForCausalLM | 131072 | — |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-32B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B) | Qwen2ForCausalLM | 131072 | — |
| [deepseek-ai/DeepSeek-R1-Distill-Llama-8B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B) | LlamaForCausalLM | 131072 | — |
| [deepseek-ai/DeepSeek-R1-0528-Qwen3-8B](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B) | Qwen3ForCausalLM | 131072 | — |
| [deepseek-ai/deepseek-coder-1.3b-instruct](https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct) | LlamaForCausalLM | 16384 | — |
| [deepseek-ai/deepseek-coder-6.7b-instruct](https://huggingface.co/deepseek-ai/deepseek-coder-6.7b-instruct) | LlamaForCausalLM | 16384 | — |
| [microsoft/Phi-3-mini-4k-instruct](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct) | Phi3ForCausalLM | 4096 | — |
| [microsoft/Phi-3-mini-128k-instruct](https://huggingface.co/microsoft/Phi-3-mini-128k-instruct) | Phi3ForCausalLM | 131072 | — |
| [microsoft/Phi-3.5-mini-instruct](https://huggingface.co/microsoft/Phi-3.5-mini-instruct) | Phi3ForCausalLM | 131072 | — |
| [microsoft/Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct) | Phi3ForCausalLM | 131072 | — |
| [microsoft/phi-4](https://huggingface.co/microsoft/phi-4) | Phi3ForCausalLM | 16384 | — |
| [microsoft/Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) | Phi3ForCausalLM | 131072 | — |
| [microsoft/Phi-4-reasoning](https://huggingface.co/microsoft/Phi-4-reasoning) | Phi3ForCausalLM | 32768 | — |
| [mistralai/Mistral-7B-Instruct-v0.3](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3) | MistralForCausalLM | 32768 | — |
| [mistralai/Mistral-Nemo-Instruct-2407](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407) | MistralForCausalLM | 131072 | — |
| [mistralai/Ministral-8B-Instruct-2410](https://huggingface.co/mistralai/Ministral-8B-Instruct-2410) | MistralForCausalLM | 32768 | — |
| [mistralai/Mistral-Small-24B-Instruct-2501](https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501) | MistralForCausalLM | 32768 | — |
| [HuggingFaceTB/SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) | LlamaForCausalLM | 8192 | — |
| [HuggingFaceTB/SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct) | LlamaForCausalLM | 8192 | — |
| [HuggingFaceTB/SmolLM2-1.7B-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) | LlamaForCausalLM | 8192 | — |
| [HuggingFaceTB/SmolLM3-3B](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) | SmolLM3ForCausalLM | 65536 | — |
| [ibm-granite/granite-3.3-2b-instruct](https://huggingface.co/ibm-granite/granite-3.3-2b-instruct) | GraniteForCausalLM | 131072 | — |
| [ibm-granite/granite-3.3-8b-instruct](https://huggingface.co/ibm-granite/granite-3.3-8b-instruct) | GraniteForCausalLM | 131072 | — |
| [ibm-granite/granite-3.2-2b-instruct](https://huggingface.co/ibm-granite/granite-3.2-2b-instruct) | GraniteForCausalLM | 131072 | — |
| [ibm-granite/granite-3.2-8b-instruct](https://huggingface.co/ibm-granite/granite-3.2-8b-instruct) | GraniteForCausalLM | 131072 | — |
| [ibm-granite/granite-4.0-h-micro](https://huggingface.co/ibm-granite/granite-4.0-h-micro) | GraniteMoeHybridForCausalLM | 131072 | — |
| [ibm-granite/granite-4.0-h-tiny](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | GraniteMoeHybridForCausalLM | 131072 | — |
| [allenai/OLMo-2-0425-1B-Instruct](https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct) | Olmo2ForCausalLM | 4096 | — |
| [allenai/OLMo-2-1124-7B-Instruct](https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct) | Olmo2ForCausalLM | 4096 | — |
| [allenai/Olmo-3-7B-Instruct](https://huggingface.co/allenai/Olmo-3-7B-Instruct) | Olmo3ForCausalLM | 65536 | — |
| [nvidia/Llama-3.1-Nemotron-Nano-8B-v1](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Nano-8B-v1) | LlamaForCausalLM | 131072 | — |
| [nvidia/Nemotron-Mini-4B-Instruct](https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct) | NemotronForCausalLM | 4096 | — |
| [google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it) | Gemma4ForConditionalGeneration | 131072 | — |
| [google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it) | Gemma4ForConditionalGeneration | 131072 | — |
| [google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it) | Gemma4ForConditionalGeneration | 262144 | — |
| [google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it) | Gemma4ForConditionalGeneration | 262144 | — |
| [TinyLlama/TinyLlama-1.1B-Chat-v1.0](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0) | LlamaForCausalLM | 2048 | — |
| [01-ai/Yi-1.5-6B-Chat](https://huggingface.co/01-ai/Yi-1.5-6B-Chat) | LlamaForCausalLM | 4096 | — |
| [01-ai/Yi-1.5-9B-Chat](https://huggingface.co/01-ai/Yi-1.5-9B-Chat) | LlamaForCausalLM | 4096 | — |
| [NousResearch/Hermes-3-Llama-3.1-8B](https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B) | LlamaForCausalLM | 131072 | — |
