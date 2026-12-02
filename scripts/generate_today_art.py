
import os
import requests
import base64
from pathlib import Path

api_key = os.environ.get("GEMINI_API_KEY")
model = "gemini-3-pro-image"
output_path = Path("docs/assets/images/posts/2026-12-02-the-monkey-and-the-wedge.jpg")
output_path.parent.mkdir(parents=True, exist_ok=True)

prompt = (
    "A minimalist ink wash painting, black and white brush stroked artwork with authentic Indian aesthetic, "
    "an ancient Hindu sage (Rishi) with serene expression, long flowing beard, hair tied in a Vedic rishi jata topknot, "
    "wearing simple ascetic dhoti and natural rudraksha beads, subtle tilak on forehead, sitting under an ancient banyan tree "
    "outside a forest ashram hermitage, a curious monkey sitting on a heavy split wooden beam with a wooden wedge in the cleft, "
    "traditional Indian brushwork, high contrast monochrome, full-bleed edge-to-edge composition, strictly no borders, "
    "no paper frames, no deckle edges, no artist seals, no stamps, no text, no color accents, contemplative and dignified atmosphere."
)

url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
payload = {
    "contents": [{"role": "user", "parts": [{"text": prompt}]}],
    "generationConfig": {
        "responseModalities": ["TEXT", "IMAGE"],
        "imageConfig": {
            "aspectRatio": "16:9",
            "imageSize": "2K"
        }
    }
}

res = requests.post(url, json=payload, headers={"Content-Type": "application/json"}, timeout=120)
res.raise_for_status()
data = res.json()

saved = False
for cand in data.get("candidates", []):
    for part in cand.get("content", {}).get("parts", []):
        inline = part.get("inlineData") or part.get("inline_data")
        if inline:
            b64_data = inline.get("data")
            img_bytes = base64.b64decode(b64_data)
            with open(output_path, "wb") as f:
                f.write(img_bytes)
            print(f"SUCCESS: {output_path} ({len(img_bytes)} bytes)")
            saved = True
            break

if not saved:
    # try flash fallback
    model = "gemini-3.1-flash-image"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    res = requests.post(url, json=payload, headers={"Content-Type": "application/json"}, timeout=120)
    res.raise_for_status()
    data = res.json()
    for cand in data.get("candidates", []):
        for part in cand.get("content", {}).get("parts", []):
            inline = part.get("inlineData") or part.get("inline_data")
            if inline:
                b64_data = inline.get("data")
                img_bytes = base64.b64decode(b64_data)
                with open(output_path, "wb") as f:
                    f.write(img_bytes)
                print(f"SUCCESS (flash): {output_path} ({len(img_bytes)} bytes)")
                saved = True
                break

if not saved:
    raise RuntimeError("Failed to generate image from Gemini API")
