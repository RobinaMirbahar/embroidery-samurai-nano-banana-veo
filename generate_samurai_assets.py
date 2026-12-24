import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

OUT_DIR = Path(__file__).parent
OUT_DIR.mkdir(parents=True, exist_ok=True)

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

CHAR_SHEET_PROMPT = """Character sheet of a tiny handmade felt-and-button samurai puppet, like a miniature textile craft toy.
Round cream-felt face with tiny stitched black bead eyes and simple embroidered brows/mouth, dark indigo wool-felt kabuto helmet with a small gold-thread crescent crest, crimson-and-navy layered felt armor stitched with tiny gold running stitches, a miniature wooden button as a round shield on his back, and a tiny toothpick-and-thread katana. Visible raw felt edges, fuzzy wool texture, and hand-sewn stitches on every seam.
Laid out on one warm natural linen cloth in clean panels: front, three-quarter, side, and back views in a row; four facial expressions as separate felt heads (calm, surprised, determined, delighted); two action poses (drawing his tiny katana, bracing with his button shield); and his craft parts laid out flat (felt helmet, armor vest, button shield, tiny katana, stitched boots).
Soft diffused daylight, macro textile photography style, no text, no labels, no watermarks."""

print("Generating Character Sheet with gemini-nano-banana-3...")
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
        print(f"Saved: {char_sheet_path}")
        break

FIRST_FRAME_PROMPT = """Use the attached image as the exact character reference: keep the exact same tiny handmade felt-and-button samurai puppet, same proportions, indigo felt helmet with gold crescent, crimson-and-navy stitched armor, and fuzzy handmade wool-felt look.
Macro photograph at fabric height, 50mm lens, shallow depth of field.
A real photoreal adult human hand holds a gleaming silver embroidery needle threaded with rich crimson-and-gold silk thread, the needle tip poised a finger's width above taut warm-beige natural linen stretched inside a wooden embroidery hoop on a sunlit oak craft table.
The tiny felt-and-button samurai stands upright on the blank linen beside the needle tip, looking up curiously at the gleaming needle with a calm embroidered expression.
Soft morning window light from the left, the wooden hoop rim and oak table falling into warm creamy bokeh blur. The hand, needle, silk thread, linen, and table are 100% photorealistic; the samurai stays a rigid miniature handmade felt craft puppet. No text, no labels, no watermarks."""

print("Generating Hero First Frame with gemini-nano-banana-3...")
with open(char_sheet_path, "rb") as f:
    char_bytes = f.read()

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
        print(f"Saved: {first_frame_path}")
        break
