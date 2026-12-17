"""
Genera video con kie.ai (Grok Imagine Video 1.5 Preview) a partir de un archivo de prompt.

Uso:
  python pipelines/kie_generate.py --prompt-file "ruta/prompt.txt" --out "ruta/salida.mp4" [--aspect 16:9] [--duration 6]
"""
import argparse, json, os, sys, time, urllib.request, urllib.error

API_KEY_PATH = os.path.join(os.path.dirname(__file__), "..", "config", "kie_api_key.txt")
CREATE_URL = "https://api.kie.ai/api/v1/jobs/createTask"
STATUS_URL = "https://api.kie.ai/api/v1/jobs/recordInfo"
MODEL = __import__("os").environ.get("KIE_MODEL", "grok-imagine-video-1-5-preview")


def load_key():
    with open(API_KEY_PATH, "r", encoding="utf-8") as f:
        return f.read().strip()


def post(url, payload, key):
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read().decode("utf-8"))


def get(url, key):
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {key}"}, method="GET")
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read().decode("utf-8"))


def download(url, dest):
    urllib.request.urlretrieve(url, dest)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt-file", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--aspect", default="16:9")
    ap.add_argument("--duration", default=None)
    ap.add_argument("--image", default=None, help="imagen local para image-to-video")
    ap.add_argument("--poll", type=int, default=15)
    args = ap.parse_args()

    with open(args.prompt_file, "r", encoding="utf-8") as f:
        prompt = f.read().strip()

    key = load_key()
    inp = {"prompt": prompt, "aspect_ratio": args.aspect}
    if args.duration:
        inp["duration"] = args.duration
    if args.image:
        boundary = "----kieupload"
        fname = os.path.basename(args.image)
        with open(args.image, "rb") as f:
            data_img = f.read()
        parts = []
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"uploadPath\"\r\n\r\nimages/user-uploads\r\n".encode())
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"fileName\"\r\n\r\n{fname}\r\n".encode())
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{fname}\"\r\nContent-Type: image/png\r\n\r\n".encode() + data_img + b"\r\n")
        parts.append(f"--{boundary}--\r\n".encode())
        body = b"".join(parts)
        req = urllib.request.Request(
            "https://kieai.redpandaai.co/api/file-stream-upload",
            data=body,
            headers={"Authorization": f"Bearer {key}", "Content-Type": f"multipart/form-data; boundary={boundary}"},
            method="POST",
        )
        with urllib.request.urlopen(req) as r:
            up = json.loads(r.read().decode("utf-8"))
        print("upload:", json.dumps(up, indent=2, ensure_ascii=False))
        img_url = up.get("data", {}).get("downloadUrl") or up.get("data", {}).get("fileUrl")
        inp["image_urls"] = [img_url]

    res = post(CREATE_URL, {"model": MODEL, "input": inp}, key)
    print("createTask:", json.dumps(res, indent=2, ensure_ascii=False))
    task_id = (res.get("data") or {}).get("taskId") or res.get("taskId")
    if not task_id:
        sys.exit("No se obtuvo taskId")

    while True:
        time.sleep(args.poll)
        st = get(f"{STATUS_URL}?taskId={task_id}", key)
        data = st.get("data") or {}
        state = data.get("state") or data.get("status")
        print("estado:", state)
        if state in ("success", "completed", "SUCCESS", "COMPLETED"):
            result = data.get("resultJson") or data.get("result") or {}
            if isinstance(result, str):
                try:
                    result = json.loads(result)
                except Exception:
                    pass
            urls = result.get("resultUrls") or result.get("videoUrls") or result.get("urls") or []
            if not urls and isinstance(data.get("resultUrls"), list):
                urls = data["resultUrls"]
            if not urls:
                print(json.dumps(st, indent=2, ensure_ascii=False))
                sys.exit("No se encontró URL de resultado")
            os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
            download(urls[0], args.out)
            print("Guardado en:", args.out)
            break
        if state in ("fail", "failed", "FAILED", "error"):
            print(json.dumps(st, indent=2, ensure_ascii=False))
            sys.exit("La tarea falló")


if __name__ == "__main__":
    main()
