import subprocess
import time
from pathlib import Path
import imageio_ffmpeg
from google import genai
from google.genai import types
from google.oauth2.credentials import Credentials

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = Path("f:/Antigravity/kaggle")
SAMURAI_60S = ROOT / "embroidery_samurai" / "15_embroidery_samurai_full_60s.mp4"
WIZARD_30S = ROOT / "crochet_wizard" / "07_crochet_wizard_full_30s.mp4"

OUT_DIR = ROOT / "embroidery_samurai"
BRIDGE_START = OUT_DIR / "17_crossover_bridge_start.jpg"
BRIDGE_MP4 = OUT_DIR / "17_crossover_bridge_8s.mp4"
CROSSOVER_RAW = OUT_DIR / "18_samurai_meets_fox_wizard_98s.mp4"
CROSSOVER_WM = OUT_DIR / "19_samurai_meets_fox_wizard_98s_watermarked.mp4"

# 1. Extract exact last frame of 60s Embroidery Samurai
subprocess.run(
    [
        FFMPEG, "-y", "-sseof", "-0.1", "-i", str(SAMURAI_60S),
        "-frames:v", "1", "-q:v", "2", str(BRIDGE_START),
    ],
    check=True,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)
print(f"Extracted bridge start frame: {BRIDGE_START}", flush=True)

# 2. Authenticate Vertex AI via gcloud
token = subprocess.check_output(
    ["gcloud.cmd", "auth", "print-access-token", "--quiet"], text=True
).strip()
client = genai.Client(
    vertexai=True,
    project="cloud-champion-innovator",
    location="us-central1",
    credentials=Credentials(token=token),
)

CROSSOVER_PROMPT = """SEAMLESS CROSSOVER BRIDGE FROM FRAME 0.0:
Image 1 is the exact continuation frame of the tiny handmade felt-and-button samurai puppet standing on the embroidered linen hoop. Macro photograph at tabletop height, 50mm lens, shallow depth of field, warm golden twilight and glowing amber lantern light, one continuous take, zero cuts, no zoom.
ANTI-MORPH LOCK:
Both characters are rigid handmade textile craft puppets moving in crisp 12fps stop-motion: (1) the tiny wool-felt samurai (indigo kabuto helmet with gold crescent, crimson-and-navy stitched armor, wooden button shield) and (2) the tiny amigurumi crochet fox wizard (burnt-orange and cream wool yarn stitches, midnight-blue crocheted wizard hat with gold star, burgundy yarn cape, tiny cinnamon-stick wand). The real human hand with the steel needle and wooden crochet hook is 100% photorealistic.

SHOT-BY-SHOT TIMELINE (8s):
- 0.0-2.5s: From the exact pose in Image 1, a glowing starry-blue and gold yarn portal blooms open right on the linen beside the crimson bridge, pulled taut by a wooden crochet hook entering gently from the right.
- 2.5-5.2s: Out of the swirling starry yarn portal hops the tiny handmade crochet fox wizard in crisp 12fps stop-motion, tipping his pointed midnight-blue wizard hat and waving his tiny cinnamon-stick wand with a shower of golden yarn sparks.
- 5.2-8.0s: The tiny felt samurai gasps in delight, gives a proud bow with his toothpick katana, and high-fives the crochet fox wizard's tiny yarn paw. Side by side, both handmade heroes turn and hop happily together toward the glowing starry yarn portal leading onto the open parchment sketchbook.

SOUND DESIGN (NO MUSIC):
Soft wool yarn zipping open into a shimmering chime portal, tiny 12fps felt and yarn hops, delicate sparkling wand chime, warm studio room tone.

NEGATIVE CONSTRAINTS:
No morphing of either craft puppet, no 3D CGI plastic look, no cuts, no zoom, no extra hands or fingers, no text, no logos, no watermarks, no music."""

image = types.Image.from_file(location=str(BRIDGE_START))
print("Submitting 8s Crossover Bridge (Samurai + Crochet Fox Wizard) to veo-3.1-fast-generate-001...", flush=True)
op = client.models.generate_videos(
    model="veo-3.1-fast-generate-001",
    prompt=CROSSOVER_PROMPT,
    image=image,
    config=types.GenerateVideosConfig(
        aspect_ratio="16:9",
        duration_seconds=8,
    ),
)
print(f"Bridge operation started: {op.name}", flush=True)
while not op.done:
    print("Waiting for Crossover Bridge (15s)...", flush=True)
    time.sleep(15)
    op = client.operations.get(op)
if op.error:
    raise SystemExit(f"Bridge error: {op.error}")

BRIDGE_MP4.write_bytes(op.response.generated_videos[0].video.video_bytes)
print(f"Saved Crossover Bridge: {BRIDGE_MP4} ({BRIDGE_MP4.stat().st_size:,} bytes)", flush=True)

# 3. Merge Samurai (60s) + Crossover Bridge (8s) + Crochet Fox Wizard (30s) = ~98s
concat_list = OUT_DIR / "concat_crossover.txt"
concat_list.write_text(
    f"file '{SAMURAI_60S.as_posix()}'\n"
    f"file '{BRIDGE_MP4.as_posix()}'\n"
    f"file '{WIZARD_30S.as_posix()}'\n",
    encoding="utf-8",
)
subprocess.run(
    [
        FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-c", "copy", str(CROSSOVER_RAW),
    ],
    check=True,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)
concat_list.unlink(missing_ok=True)
print(f"Saved raw 98s crossover: {CROSSOVER_RAW} ({CROSSOVER_RAW.stat().st_size:,} bytes)", flush=True)

# 4. Burn Robina Mirbahar watermark onto the full 98s crossover master
vf = (
    "drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':"
    "text='Robina Mirbahar':"
    "fontcolor=white@0.82:fontsize=26:"
    "shadowcolor=black@0.6:shadowx=2:shadowy=2:"
    "x=w-tw-28:y=h-th-22"
)
subprocess.run(
    [
        FFMPEG, "-y", "-i", str(CROSSOVER_RAW),
        "-vf", vf,
        "-c:v", "libx264", "-crf", "18", "-preset", "fast",
        "-c:a", "copy",
        str(CROSSOVER_WM),
    ],
    check=True,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)
print(f"SUCCESS! Saved watermarked 98s crossover master: {CROSSOVER_WM} ({CROSSOVER_WM.stat().st_size:,} bytes)", flush=True)
