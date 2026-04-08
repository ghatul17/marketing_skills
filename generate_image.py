import os
import base64
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NANO_BANANA_API_KEY")
if not API_KEY:
    raise ValueError("NANO_BANANA_API_KEY not found in .env file")

def generate_image(prompt: str, output_dir: str = "generated_images") -> str:
    """Generate an image using Nano Banana (Gemini) API and save it locally."""

    os.makedirs(output_dir, exist_ok=True)

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image:generateContent"

    payload = {
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ],
        "generationConfig": {
            "responseModalities": ["TEXT", "IMAGE"]
        }
    }

    headers = {
        "x-goog-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    print(f"Generating image for prompt: '{prompt}'...")
    response = requests.post(url, json=payload, headers=headers)

    if response.status_code != 200:
        raise Exception(f"API Error {response.status_code}: {response.text}")

    data = response.json()

    # Extract image from response
    for candidate in data.get("candidates", []):
        for part in candidate.get("content", {}).get("parts", []):
            if "inlineData" in part:
                image_data = base64.b64decode(part["inlineData"]["data"])
                mime_type = part["inlineData"].get("mimeType", "image/png")
                ext = mime_type.split("/")[-1]
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"{output_dir}/image_{timestamp}.{ext}"
                with open(filename, "wb") as f:
                    f.write(image_data)
                print(f"✅ Image saved: {filename}")
                return filename

    raise Exception("No image found in API response")


if __name__ == "__main__":
    import sys

    prompt = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else (
        "A clean modern study abroad app UI screenshot, dark background, "
        "red accent colors, showing university cards and a global map"
    )

    output_path = generate_image(prompt)
    print(f"\nDone! Image saved at: {output_path}")
