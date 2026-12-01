"""Queue FLUX.1-schnell jobs on the pod's local ComfyUI (127.0.0.1:18188) and save PNGs.
Usage (inside the pod): python3 gen.py jobs.json OUTDIR
jobs.json = [{"name": "mito", "prompt": "...", "w": 1024, "h": 1024, "seeds": [1, 2, 3]}]"""
import json, sys, time, urllib.request, os

API = "http://127.0.0.1:18188"
CKPT = "flux1-schnell-fp8.safetensors"


def wf(prompt, w, h, seed, prefix):
    return {
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": CKPT}},
        "2": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["1", 1]}},
        "3": {"class_type": "CLIPTextEncode", "inputs": {"text": "", "clip": ["1", 1]}},
        "4": {"class_type": "EmptySD3LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "5": {"class_type": "KSampler", "inputs": {"model": ["1", 0], "positive": ["2", 0], "negative": ["3", 0],
              "latent_image": ["4", 0], "seed": seed, "steps": 4, "cfg": 1.0, "sampler_name": "euler",
              "scheduler": "simple", "denoise": 1.0}},
        "6": {"class_type": "VAEDecode", "inputs": {"samples": ["5", 0], "vae": ["1", 2]}},
        "7": {"class_type": "SaveImage", "inputs": {"images": ["6", 0], "filename_prefix": prefix}},
    }


def post(path, data):
    r = urllib.request.Request(API + path, json.dumps(data).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r))


def main():
    jobs, out = json.load(open(sys.argv[1])), sys.argv[2]
    os.makedirs(out, exist_ok=True)
    ids = []
    for j in jobs:
        for s in j.get("seeds", [1]):
            pid = post("/prompt", {"prompt": wf(j["prompt"], j.get("w", 1024), j.get("h", 1024), s,
                                                f"{out.strip('/').split('/')[-1]}/{j['name']}_s{s}")})["prompt_id"]
            ids.append(pid)
    print("queued", len(ids), flush=True)
    for pid in ids:
        while True:
            h = json.load(urllib.request.urlopen(f"{API}/history/{pid}"))
            if pid in h:
                break
            time.sleep(1)
    print("done", len(ids), flush=True)


if __name__ == "__main__":
    main()
