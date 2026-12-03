import os
import requests
import base64
from pathlib import Path

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("ERROR: GEMINI_API_KEY not set")
    exit(1)

output_path = Path("docs/assets/images/posts/2026-12-03-the-hare-in-the-moon.jpg")
output_path.parent.mkdir(parents=True, exist_ok=True)

prompt = (
    "A minimalist ink wash painting, black and white brush stroked artwork with authentic ancient aesthetic, "
    "a serene Buddhist monk with clean shaved head and draped monastic robes, no beads, no topknot, "
    "sitting calmly in quiet contemplation in a bamboo grove, "
    "a serene hare gazing upward at a radiant full moon reflected in a calm forest pond, "
    "traditional brushwork, high contrast monochrome, full-bleed edge-to-edge composition, "
    "strictly no borders, no paper frames, no deckle edges, no artist seals, no stamps, no text, "
    "no color accents, serene and dignified atmosphere."
)

models = ["gemini-3-pro-image", "gemini-3.1-flash-image"]
saved = False

for model in models:
    print(f"Trying image generation with model: {model}")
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
    try:
        res = requests.post(url, json=payload, headers={"Content-Type": "application/json"}, timeout=120)
        print(f"Status code: {res.status_code}")
        if res.status_code == 200:
            data = res.json()
            for cand in data.get("candidates", []):
                for part in cand.get("content", {}).get("parts", []):
                    inline = part.get("inlineData") or part.get("inline_data")
                    if inline:
                        b64_data = inline.get("data")
                        img_bytes = base64.b64decode(b64_data)
                        output_path.write_bytes(img_bytes)
                        print(f"Successfully generated and saved image to {output_path} using {model}")
                        saved = True
                        break
                if saved:
                    break
            if saved:
                break
        else:
            print(f"Response error: {res.text[:500]}")
    except Exception as e:
        print(f"Exception with {model}: {e}")

if not saved:
    print("ERROR: Failed to generate image")
    exit(1)
