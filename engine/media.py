"""Remote Kaggle batch job. The launcher prepends a validated options dictionary."""
import os
import subprocess
import sys
import tempfile

def generate():
    import torch
    from diffusers import DiffusionPipeline
    from diffusers.utils import export_to_video

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA GPU gerekli")
    repo=OPTIONS["repo"]
    video=OPTIONS["kind"]=="video"
    wan="Wan-AI/" in repo
    bf16=torch.cuda.is_bf16_supported() and not repo.endswith("CogVideoX-2b")
    dtype=torch.bfloat16 if bf16 else torch.float16
    print("STUDIO> Model yükleniyor",torch.cuda.get_device_name(),dtype,flush=True)
    kwargs=dict(torch_dtype=dtype,use_safetensors=True)
    if wan:
        from diffusers import AutoencoderKLWan
        kwargs["vae"]=AutoencoderKLWan.from_pretrained(repo,subfolder="vae",torch_dtype=torch.float32,use_safetensors=True)
        if not bf16:
            from transformers import UMT5EncoderModel
            kwargs["text_encoder"]=UMT5EncoderModel.from_pretrained(repo,subfolder="text_encoder",torch_dtype=torch.float32,use_safetensors=True)
    pipe=DiffusionPipeline.from_pretrained(repo,**kwargs)
    if hasattr(pipe.vae,"enable_tiling"):
        pipe.vae.enable_tiling()
    if hasattr(pipe.vae,"enable_slicing"):
        pipe.vae.enable_slicing()
    pipe.enable_model_cpu_offload()
    w,h=map(int,OPTIONS["size"].split("x"))
    args=dict(prompt=OPTIONS["prompt"],num_inference_steps=OPTIONS["steps"],
              generator=torch.Generator("cpu").manual_seed(OPTIONS["seed"]),width=w,height=h)
    print("STUDIO> Üretim başladı",flush=True)
    if video:
        fps=24 if "Wan2.2" in repo or "LTX" in repo else 15 if wan else 8
        args.update(num_frames=OPTIONS["frames"],guidance_scale=5.0 if wan else 6.0)
        if "LTX" in repo:
            args["negative_prompt"]="jitter, blurry, distorted"
        frames=pipe(**args).frames[0]
        export_to_video(frames,"/kaggle/working/studio.mp4",fps=fps)
    else:
        if "turbo" in repo.lower():
            args.update(guidance_scale=0.0)
        pipe(**args).images[0].save("/kaggle/working/studio.png")
    print("STUDIO> Çıktı kaydedildi",flush=True)

if __name__=="__main__":
    subprocess.run(["nvidia-smi","-L"],check=True)
    with tempfile.TemporaryDirectory(dir="/tmp") as tmp:
        os.environ.update(HF_HOME=tmp+"/hf",HF_HUB_DISABLE_TELEMETRY="1")
        packages=tmp+"/packages"
        subprocess.run([sys.executable,"-m","pip","install","--quiet","--no-cache-dir",
                        "--target",packages,"--no-deps","diffusers>=0.36,<1","accelerate>=1.2,<2",
                        "imageio-ffmpeg","sentencepiece","ftfy","imageio","safetensors"],check=True)
        sys.path.insert(0,packages)
        generate()
