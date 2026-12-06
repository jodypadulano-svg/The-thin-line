"""Genera un'immagine col workflow FLUX 3 multireferenza di ComfyUI (locale).
Uso: python comfy_genera.py <prompt.txt> <uscita.png> <rif1> [rif2] [rif3] [--seed N] [--w 1344 --h 768]"""
import io, json, sys, time, uuid, urllib.request, urllib.parse, random
from PIL import Image

URL = "http://127.0.0.1:8188"

def upload(path):
    im = Image.open(path).convert("RGB")
    im.thumbnail((1024, 1024))
    buf = io.BytesIO(); im.save(buf, "PNG")
    name = "tl_%s.png" % uuid.uuid4().hex[:10]
    b = uuid.uuid4().hex
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{name}\"\r\n"
            f"Content-Type: image/png\r\n\r\n").encode() + buf.getvalue() + \
           f"\r\n--{b}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n--{b}--\r\n".encode()
    req = urllib.request.Request(URL + "/upload/image", data=body,
                                 headers={"Content-Type": "multipart/form-data; boundary=" + b})
    return json.load(urllib.request.urlopen(req))["name"]

def main():
    args = sys.argv[1:]
    opts = {"--seed": str(random.randint(1, 2**31)), "--w": "1344", "--h": "768"}
    pos = []
    i = 0
    while i < len(args):
        if args[i] in opts:
            opts[args[i]] = args[i + 1]; i += 2
        else:
            pos.append(args[i]); i += 1
    prompt_file, out, refs = pos[0], pos[1], pos[2:5]
    testo = open(prompt_file, encoding="utf-8").read().strip()

    g = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "flux3-image-klein-bf16.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_4b_bf16.safetensors", "type": "flux3", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae.safetensors"}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"text": testo, "clip": ["2", 0]}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"text": "", "clip": ["2", 0]}},
    }
    cond = ["4", 0]
    for k, r in enumerate(refs):
        li, ve, rl = str(10 + 3 * k), str(11 + 3 * k), str(12 + 3 * k)
        g[li] = {"class_type": "LoadImage", "inputs": {"image": upload(r)}}
        g[ve] = {"class_type": "VAEEncode", "inputs": {"pixels": [li, 0], "vae": ["3", 0]}}
        g[rl] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": cond, "latent": [ve, 0]}}
        cond = [rl, 0]
    g["30"] = {"class_type": "EmptyFlux2LatentImage", "inputs": {"width": int(opts["--w"]), "height": int(opts["--h"]), "batch_size": 1}}
    g["31"] = {"class_type": "KSampler", "inputs": {"seed": int(opts["--seed"]), "steps": 15, "cfg": 1, "sampler_name": "er_sde",
               "scheduler": "simple", "denoise": 1, "model": ["1", 0], "positive": cond, "negative": ["5", 0], "latent_image": ["30", 0]}}
    g["32"] = {"class_type": "VAEDecode", "inputs": {"samples": ["31", 0], "vae": ["3", 0]}}
    g["33"] = {"class_type": "SaveImage", "inputs": {"filename_prefix": "thin_line", "images": ["32", 0]}}

    req = urllib.request.Request(URL + "/prompt", data=json.dumps({"prompt": g, "client_id": uuid.uuid4().hex}).encode(),
                                 headers={"Content-Type": "application/json"})
    pid = json.load(urllib.request.urlopen(req))["prompt_id"]
    print("avviato", pid, "seed", opts["--seed"], flush=True)
    t0 = time.time()
    while True:
        time.sleep(3)
        h = json.load(urllib.request.urlopen(URL + "/history/" + pid))
        if pid in h:
            st = h[pid].get("status", {})
            if st.get("status_str") == "error":
                print("ERRORE", json.dumps(st)[:1500]); sys.exit(1)
            outs = h[pid].get("outputs", {}).get("33", {}).get("images")
            if outs:
                im = outs[0]
                q = urllib.parse.urlencode({"filename": im["filename"], "subfolder": im["subfolder"], "type": im["type"]})
                open(out, "wb").write(urllib.request.urlopen(URL + "/view?" + q).read())
                print("fatto in %.0f s ->" % (time.time() - t0), out); return
        if time.time() - t0 > 900:
            print("TIMEOUT"); sys.exit(1)

main()
