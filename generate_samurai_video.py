import os
import subprocess
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.oauth2.credentials import Credentials

load_dotenv(Path("f:/Antigravity/kaggle/.env"))

OUT_DIR = Path(__file__).parent
FIRST_FRAME = OUT_DIR / "02_first_frame.jpg"
PROMPT_FILE = OUT_DIR / "03_video_prompt.md"
OUT_VIDEO = OUT_DIR / "04_embroidery_samurai.mp4"

token = subprocess.check_output(
    ["gcloud.cmd", "auth", "print-access-token", "--quiet"], text=True
).strip()
creds = Credentials(token=token)
client = genai.Client(
    vertexai=True,
    project="cloud-champion-innovator",
    location="us-central1",
    credentials=creds,
)

prompt_text = PROMPT_FILE.read_text(encoding="utf-8")
# Extract the core prompt below "## Video Generation Prompt"
if "## Video Generation Prompt" in prompt_text:
    prompt_text = prompt_text.split("## Video Generation Prompt", 1)[1].split("\n", 1)[1].strip()

image = types.Image.from_file(location=str(FIRST_FRAME))

MODELS = [
    "veo-3.1-fast-generate-001",
    "veo-3.1-generate-001",
    "veo-3.1-fast-generate-preview",
]

operation = None
used_model = None
for model_name in MODELS:
    try:
        print(f"Submitting image-to-video job to {model_name}...")
        operation = client.models.generate_videos(
            model=model_name,
            prompt=prompt_text,
            image=image,
            config=types.GenerateVideosConfig(
                aspect_ratio="16:9",
                duration_seconds=8,
            ),
        )
        used_model = model_name
        break
    except Exception as e:
        print(f"{model_name} failed: {e}")

if operation is None:
    raise SystemExit("All Veo models failed to start.")

print(f"Operation started on {used_model}: {operation.name}")
while not operation.done:
    print("Waiting for video generation (15s)...", flush=True)
    time.sleep(15)
    operation = client.operations.get(operation)

if operation.error:
    raise SystemExit(f"Video generation error: {operation.error}")

generated_video = operation.response.generated_videos[0]
if generated_video.video.video_bytes:
    OUT_VIDEO.write_bytes(generated_video.video.video_bytes)
else:
    client.files.download(file=generated_video.video)
    generated_video.video.save(str(OUT_VIDEO))
print(f"SUCCESS! Saved video to: {OUT_VIDEO} ({OUT_VIDEO.stat().st_size:,} bytes)")
