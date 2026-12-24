import subprocess
from pathlib import Path
from google import genai
from google.genai import types
from google.oauth2.credentials import Credentials

OUT_DIR = Path(__file__).parent
OUT_DIR.mkdir(parents=True, exist_ok=True)

token = subprocess.check_output(
    ["gcloud.cmd", "auth", "print-access-token", "--quiet"], text=True
).strip()
client = genai.Client(
    vertexai=True,
    project="cloud-champion-innovator",
    location="global",
    credentials=Credentials(token=token),
)

CHAR_SHEET_PROMPT = """Character sheet of a tiny handmade amigurumi crochet fox wizard puppet, like a miniature yarn craft toy.
Warm burnt-orange and cream wool yarn stitches, tiny shiny black safety-eye beads, pointed midnight-blue crocheted wizard hat with a tiny stitched gold star, a miniature burgundy yarn cape fastened with a tiny brass button, and a tiny cinnamon-stick magic wand tipped with a golden yarn spark. Visible crochet single-stitch loops, fuzzy soft wool fibers, and hand-stitched seams everywhere.
Laid out on one warm natural linen cloth in clean panels: front, three-quarter, side, and back views in a row; four facial expressions as separate crocheted fox heads (curious, surprised, casting a spell, delighted); two action poses (raising his cinnamon-stick wand, peeking from under his wizard hat); and his craft parts laid out flat (crocheted hat, burgundy cape, wand, tiny yarn boots).
Soft diffused morning daylight, macro textile photography style, no text, no labels, no watermarks."""

print("Generating Crochet Fox Wizard Character Sheet with gemini-nano-banana-3...", flush=True)
resp1 = client.models.generate_content(
    model="gemini-nano-banana-3",
    contents=CHAR_SHEET_PROMPT,
    config=types.GenerateContentConfig(
        response_modalities=["IMAGE"],
        image_config=types.ImageConfig(aspect_ratio="16:9", image_size="2K"),
    ),
)

char_sheet_path = OUT_DIR / "01_character_sheet.png"
for part in resp1.candidates[0].content.parts:
    if part.inline_data is not None:
        char_sheet_path.write_bytes(part.inline_data.data)
        print(f"Saved: {char_sheet_path} ({char_sheet_path.stat().st_size:,} bytes)", flush=True)
        break

FIRST_FRAME_PROMPT = """Use the attached image as the exact character reference: keep the exact same tiny handmade amigurumi crochet fox wizard puppet, same proportions, midnight-blue crocheted wizard hat with gold star, burgundy yarn cape, cinnamon-stick wand, and fuzzy handmade wool-yarn stitch texture.
Macro photograph at tabletop height, 50mm lens, shallow depth of field.
A real photoreal adult human hand holds a smooth wooden crochet hook looped with shimmering starry-blue and gold yarn, the hook tip poised a finger's width above a warm oak craft table covered with an open vintage parchment sketchbook and soft balls of yarn in the background.
The tiny crochet fox wizard stands upright on the open sketchbook page beside the crochet hook tip, looking up curiously at the glowing yarn loop with wide shiny bead eyes.
Soft morning window light from the left, the oak table and yarn balls falling into warm creamy bokeh blur. The hand, wooden crochet hook, yarn, sketchbook, and table are 100% photorealistic; the fox wizard stays a rigid miniature handmade crochet craft puppet. No text, no labels, no watermarks."""

print("Generating Hero First Frame with gemini-nano-banana-3...", flush=True)
char_bytes = char_sheet_path.read_bytes()

resp2 = client.models.generate_content(
    model="gemini-nano-banana-3",
    contents=[
        types.Part.from_bytes(data=char_bytes, mime_type="image/png"),
        FIRST_FRAME_PROMPT,
    ],
    config=types.GenerateContentConfig(
        response_modalities=["IMAGE"],
        image_config=types.ImageConfig(aspect_ratio="16:9", image_size="2K"),
    ),
)

first_frame_path = OUT_DIR / "02_first_frame.png"
for part in resp2.candidates[0].content.parts:
    if part.inline_data is not None:
        first_frame_path.write_bytes(part.inline_data.data)
        print(f"Saved: {first_frame_path} ({first_frame_path.stat().st_size:,} bytes)", flush=True)
        break
