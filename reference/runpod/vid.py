"""Wan 2.2 TI2V-5B image-to-video on the pod's local ComfyUI. Usage: python3 vid.py jobs.json
jobs.json = [{"name": "v_energy", "image": "c/c_energy_s2_00001_.png", "prompt": "..."}]  (image relative to ComfyUI/output)
Each clip: 1024x640, 97 frames (4 s at 24 fps), 20 steps, saved as mp4 under output/loops/."""
import json, sys, time, shutil, urllib.request, os

API = "http://127.0.0.1:18188"
ROOT = "/workspace/runpod-slim/ComfyUI"
NEG = "text, watermark, logo, blurry, distorted, jittery, flicker, low quality, cartoon"


def wf(name, image, prompt, seed=7):
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_ti2v_5B_fp16.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "wan2.2_vae.safetensors"}},
        "4": {"class_type": "LoadImage", "inputs": {"image": image}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["2", 0]}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"text": NEG, "clip": ["2", 0]}},
        "7": {"class_type": "Wan22ImageToVideoLatent", "inputs": {"vae": ["3", 0], "width": 1024, "height": 640, "length": 97, "batch_size": 1, "start_image": ["4", 0]}},
        "8": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["1", 0], "shift": 8.0}},
        "9": {"class_type": "KSampler", "inputs": {"model": ["8", 0], "positive": ["5", 0], "negative": ["6", 0], "latent_image": ["7", 0],
              "seed": seed, "steps": 20, "cfg": 5.0, "sampler_name": "uni_pc", "scheduler": "simple", "denoise": 1.0}},
        "10": {"class_type": "VAEDecode", "inputs": {"samples": ["9", 0], "vae": ["3", 0]}},
        "11": {"class_type": "CreateVideo", "inputs": {"images": ["10", 0], "fps": 24}},
        "12": {"class_type": "SaveVideo", "inputs": {"video": ["11", 0], "filename_prefix": f"loops/{name}", "format": "mp4", "codec": "h264"}},
    }


def main():
    jobs = json.load(open(sys.argv[1]))
    ids = []
    for j in jobs:
        dst = f"{j['name']}_src.png"
        shutil.copy(f"{ROOT}/output/{j['image']}", f"{ROOT}/input/{dst}")
        r = urllib.request.Request(API + "/prompt", json.dumps({"prompt": wf(j["name"], dst, j["prompt"])}).encode(), {"Content-Type": "application/json"})
        ids.append((j["name"], json.load(urllib.request.urlopen(r))["prompt_id"]))
    print("queued", len(ids), flush=True)
    t0 = time.time()
    for name, pid in ids:
        while True:
            h = json.load(urllib.request.urlopen(f"{API}/history/{pid}"))
            if pid in h:
                st = h[pid].get("status", {})
                print(name, st.get("status_str"), round(time.time() - t0), "s", flush=True)
                break
            time.sleep(3)
    print("ALL_DONE", flush=True)


if __name__ == "__main__":
    main()
