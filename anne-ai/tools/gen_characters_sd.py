import json, sys, time, torch
from pathlib import Path
from diffusers import StableDiffusionPipeline, StableDiffusionImg2ImgPipeline, DPMSolverMultistepScheduler
from PIL import Image
torch.set_num_threads(4)
M="/home/user/models/meinamix11"
pipe=StableDiffusionPipeline.from_pretrained(M, torch_dtype=torch.float32, safety_checker=None, requires_safety_checker=False)
pipe.scheduler=DPMSolverMultistepScheduler.from_config(pipe.scheduler.config, use_karras_sigmas=True, algorithm_type="dpmsolver++")
import os
LCM=os.environ.get("LCM","1")=="1"
if LCM:
    from diffusers import LCMScheduler
    pipe.load_lora_weights("/home/user/models/lcm/pytorch_lora_weights.safetensors"); pipe.fuse_lora()
    pipe.scheduler=LCMScheduler.from_config(pipe.scheduler.config)
i2i=StableDiffusionImg2ImgPipeline(**pipe.components)
NEG="lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, jpeg artifacts, signature, watermark, username, blurry, nsfw, multiple people, 2girls, 2boys, deformed, ugly face"
jobs=json.load(open(sys.argv[1]))
for j in jobs:
    out=Path(j["out"]); 
    if out.exists() and not j.get("force"): continue
    out.parent.mkdir(parents=True, exist_ok=True)
    g=torch.Generator().manual_seed(j["seed"]); t=time.time()
    neg=NEG+", "+j.get("neg","")
    if j.get("init"):
        init=Image.open(j["init"]).convert("RGB").resize((j.get("w",512),j.get("h",768)))
        im=i2i(j["prompt"], image=init, strength=j.get("strength",0.55), negative_prompt=neg, num_inference_steps=j.get("steps",12 if LCM else 26), guidance_scale=j.get("cfg",1.6 if LCM else 7), generator=g).images[0]
    else:
        im=pipe(j["prompt"], negative_prompt=neg, width=j.get("w",512), height=j.get("h",768), num_inference_steps=j.get("steps",7 if LCM else 22), guidance_scale=j.get("cfg",1.6 if LCM else 7), generator=g).images[0]
    im.save(out); print(out.name, f"{time.time()-t:.0f}s", flush=True)
