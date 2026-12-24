import subprocess
import time
from pathlib import Path
import imageio_ffmpeg
from google import genai
from google.genai import types
from google.oauth2.credentials import Credentials

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
OUT_DIR = Path(__file__).parent

START_IMAGE = OUT_DIR / "02_first_frame.png"

SEGMENTS = [
    (
        START_IMAGE,
        OUT_DIR / "03_crochet_wizard_part1.mp4",
        "Part 1",
        """FRAME 0.0 LOCK:
Image 1 exactly, already alive: macro photograph at tabletop height, 50mm lens, shallow depth of field, warm morning daylight on an oak craft table and open vintage parchment sketchbook, one continuous take, zero cuts, no zoom.
ANTI-MORPH LOCK:
The tiny handmade amigurumi crochet fox wizard (burnt-orange and cream wool yarn stitches, midnight-blue crocheted wizard hat with gold star, burgundy yarn cape, cinnamon-stick wand, shiny black bead eyes) never morphs or melts and moves in crisp 12fps stop-motion. The real human hand with the smooth wooden crochet hook and starry-blue yarn is 100% photorealistic.

SHOT-BY-SHOT TIMELINE (8s):
- 0.0-2.0s: The wooden crochet hook taps the parchment page twice beside the fox wizard. He flinches slightly, tilts his pointed midnight-blue hat curiously, and watches the shimmering starry-blue yarn loop.
- 2.0-5.2s: The hand loops and pulls starry-blue and gold yarn swiftly across the sketchbook, blooming in 2 crisp frames into a swirling crocheted night-sky portal and tiny floating golden yarn stars.
- 5.2-8.0s: A loose golden yarn star floats gently toward the fox wizard's nose; he hops back in delighted 12fps stop-motion, shiny bead eyes wide, and raises his tiny cinnamon-stick wand in wonder.

SOUND DESIGN (NO MUSIC):
Two soft wooden hook taps on parchment, smooth wool yarn sliding through crochet loops, tiny 12fps yarn footsteps, delicate sparkling wool chimes, quiet sunlit studio room tone.

NEGATIVE CONSTRAINTS:
No morphing of the crochet fox wizard, no 3D CGI plastic look, no cuts, no zoom, no extra hands or fingers, no text, no logos, no watermarks, no music.""",
    ),
    (
        OUT_DIR / "04_part2_start_frame.jpg",
        OUT_DIR / "04_crochet_wizard_part2.mp4",
        "Part 2",
        """SEAMLESS CONTINUATION FROM FRAME 0.0:
Image 1 is the exact continuation frame. Macro photograph at tabletop height, 50mm lens, shallow depth of field, warm morning daylight and soft golden yarn glow, one continuous take, zero cuts, no zoom.
The tiny handmade amigurumi crochet fox wizard never morphs or melts and moves in crisp 12fps stop-motion. The real human hand with the wooden crochet hook is 100% photorealistic.

SHOT-BY-SHOT TIMELINE (8s):
- 0.0-2.8s: From the exact pose in Image 1, the real hand loops cream-and-gold yarn with the wooden crochet hook, stitching a miniature floating crocheted owl companion and a tiny open yarn spellbook on the sketchbook page.
- 2.8-5.5s: The tiny crocheted owl flaps its fuzzy yarn wings in 12fps stop-motion and flutters gently down to perch on the fox wizard's burgundy cape shoulder.
- 5.5-8.0s: The fox wizard beams proudly, flicks his tiny cinnamon-stick wand, and sends a swirl of golden yarn-sparks dancing over the miniature spellbook.

SOUND DESIGN (NO MUSIC):
Soft yarn pulling through crochet loops, gentle fuzzy wing flutters, tiny wand swish and sparkling thread chime, quiet studio room tone.

NEGATIVE CONSTRAINTS:
No morphing of the crochet fox wizard, no 3D CGI plastic look, no cuts, no zoom, no extra hands or fingers, no text, no logos, no watermarks, no music.""",
    ),
    (
        OUT_DIR / "05_part3_start_frame.jpg",
        OUT_DIR / "05_crochet_wizard_part3.mp4",
        "Part 3",
        """SEAMLESS CONTINUATION FROM FRAME 0.0:
Image 1 is the exact continuation frame. Macro photograph at tabletop height, 50mm lens, shallow depth of field, warm golden yarn glow and morning daylight, one continuous take, zero cuts, no zoom.
The tiny handmade amigurumi crochet fox wizard (with his tiny crocheted owl) never morphs or melts and moves in crisp 12fps stop-motion. The real human hand with the wooden crochet hook is 100% photorealistic.

SHOT-BY-SHOT TIMELINE (8s):
- 0.0-3.0s: From the exact pose in Image 1, the real hand pulls rich emerald, stone-gray, and warm amber yarn across the far side of the open sketchbook, blooming in 2 crisp frames into a cozy miniature crocheted wizard tower with glowing amber yarn windows and a stitched winding path.
- 3.0-6.0s: The fox wizard hops eagerly onto the stitched yarn path and trots in crisp 12fps stop-motion toward the cozy crocheted tower, his burgundy cape bobbing behind him.
- 6.0-8.0s: He pauses in front of the glowing amber tower doorway, looking up in awe as tiny crocheted stars twinkle above the tower spire.

SOUND DESIGN (NO MUSIC):
Smooth wool yarn stitching, soft fabric rustles for 12fps footsteps, warm cozy room tone.

NEGATIVE CONSTRAINTS:
No morphing of the crochet fox wizard, no 3D CGI plastic look, no cuts, no zoom, no extra hands or fingers, no text, no logos, no watermarks, no music.""",
    ),
    (
        OUT_DIR / "06_part4_start_frame.jpg",
        OUT_DIR / "06_crochet_wizard_part4.mp4",
        "Part 4",
        """SEAMLESS CONTINUATION FROM FRAME 0.0:
Image 1 is the exact continuation frame. Macro photograph at tabletop height, 50mm lens, shallow depth of field, warm golden yarn glow and soft morning daylight, one continuous take, zero cuts, no zoom.
The tiny handmade amigurumi crochet fox wizard never morphs or melts and moves in crisp 12fps stop-motion. The real human hand with the wooden crochet hook is 100% photorealistic.

SHOT-BY-SHOT TIMELINE (8s):
- 0.0-2.8s: From the exact pose in Image 1, the real hand ties off the final golden yarn loop, gently lays the smooth wooden crochet hook down beside the open sketchbook, and withdraws softly into warm bokeh.
- 2.8-5.8s: Standing proudly on the stitched path before his glowing crocheted wizard tower and starry yarn sky, the tiny crochet fox wizard turns to face the camera and tips his pointed midnight-blue wizard hat with one felt-and-yarn paw.
- 5.8-8.0s: He gives a warm celebratory wave with his tiny cinnamon-stick wand as golden yarn sparkles drift gently across the completed sketchbook world. Hold.

SOUND DESIGN (NO MUSIC):
Soft wooden click as the crochet hook rests on the oak table, tiny 12fps yarn rustle as he tips his hat, delicate sparkling chimes, peaceful studio room tone.

NEGATIVE CONSTRAINTS:
No morphing of the crochet fox wizard, no 3D CGI plastic look, no cuts, no zoom, no extra hands or fingers, no text, no logos, no watermarks, no music.""",
    ),
]

FULL_30S = OUT_DIR / "07_crochet_wizard_full_30s.mp4"
FULL_30S_WM = OUT_DIR / "08_crochet_wizard_full_30s_watermarked.mp4"

def extract_last_frame(video_path: Path, out_jpg: Path):
    subprocess.run(
        [
            FFMPEG, "-y", "-sseof", "-0.1", "-i", str(video_path),
            "-frames:v", "1", "-q:v", "2", str(out_jpg),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"Extracted last frame: {out_jpg}", flush=True)

def get_client():
    token = subprocess.check_output(
        ["gcloud.cmd", "auth", "print-access-token", "--quiet"], text=True
    ).strip()
    return genai.Client(
        vertexai=True,
        project="cloud-champion-innovator",
        location="us-central1",
        credentials=Credentials(token=token),
    )

def render_segment(client, start_frame: Path, prompt: str, out_mp4: Path, label: str):
    image = types.Image.from_file(location=str(start_frame))
    print(f"Submitting {label} (+8s) to veo-3.1-fast-generate-001...", flush=True)
    op = client.models.generate_videos(
        model="veo-3.1-fast-generate-001",
        prompt=prompt,
        image=image,
        config=types.GenerateVideosConfig(
            aspect_ratio="16:9",
            duration_seconds=8,
        ),
    )
    print(f"{label} operation started: {op.name}", flush=True)
    while not op.done:
        print(f"Waiting for {label} (15s)...", flush=True)
        time.sleep(15)
        op = client.operations.get(op)
    if op.error:
        raise SystemExit(f"{label} error: {op.error}")
    vid = op.response.generated_videos[0].video
    out_mp4.write_bytes(vid.video_bytes)
    print(f"Saved {label}: {out_mp4} ({out_mp4.stat().st_size:,} bytes)", flush=True)

rendered_parts = []
prev_video = None

for frame_path, mp4_path, label, prompt in SEGMENTS:
    if prev_video is not None:
        extract_last_frame(prev_video, frame_path)
    client = get_client()
    render_segment(client, frame_path, prompt, mp4_path, label)
    rendered_parts.append(mp4_path)
    prev_video = mp4_path

# Merge all 4 parts cleanly and trim to 30.0s
concat_list = OUT_DIR / "concat_30s.txt"
concat_list.write_text(
    "\n".join(f"file '{p.name}'" for p in rendered_parts) + "\n",
    encoding="utf-8",
)
subprocess.run(
    [
        FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-t", "30", "-c", "copy", str(FULL_30S),
    ],
    check=True,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)
concat_list.unlink(missing_ok=True)
print(f"Saved full 30s video: {FULL_30S} ({FULL_30S.stat().st_size:,} bytes)", flush=True)

# Burn Robina Mirbahar watermark
vf = (
    "drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':"
    "text='Robina Mirbahar':"
    "fontcolor=white@0.82:fontsize=26:"
    "shadowcolor=black@0.6:shadowx=2:shadowy=2:"
    "x=w-tw-28:y=h-th-22"
)
subprocess.run(
    [
        FFMPEG, "-y", "-i", str(FULL_30S),
        "-vf", vf,
        "-c:v", "libx264", "-crf", "18", "-preset", "fast",
        "-c:a", "copy",
        str(FULL_30S_WM),
    ],
    check=True,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)
print(f"SUCCESS! Saved watermarked 30s master: {FULL_30S_WM} ({FULL_30S_WM.stat().st_size:,} bytes)", flush=True)
