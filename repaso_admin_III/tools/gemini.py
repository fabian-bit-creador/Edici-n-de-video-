import base64, json, sys, urllib.request, mimetypes
API = "https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"

def ask(prompt, files=(), model="gemini-3.5-flash", json_mode=False, temperature=0.1):
    parts = []
    for f in files:
        mt = mimetypes.guess_type(f)[0] or "application/octet-stream"
        if f.endswith(".mp3"): mt = "audio/mpeg"
        parts.append({"inline_data": {"mime_type": mt, "data": base64.b64encode(open(f, "rb").read()).decode()}})
    parts.append({"text": prompt})
    body = {"contents": [{"parts": parts}], "generationConfig": {"temperature": temperature}}
    if json_mode: body["generationConfig"]["responseMimeType"] = "application/json"
    import time, urllib.error
    for attempt in range(8):
        req = urllib.request.Request(API.format(m=model), data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                d = json.load(r)
            break
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and attempt < 7:
                time.sleep(min(60, 5 * 2 ** attempt)); continue
            raise
    return "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"])

if __name__ == "__main__":
    print(ask(sys.argv[1], sys.argv[2:]))
