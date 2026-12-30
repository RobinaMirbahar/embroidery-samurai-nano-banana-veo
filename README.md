# Embroidery Samurai Meets Crochet Fox Wizard (Nano Banana 3 + Veo 3.1 Fast)

![Embroidery Samurai Meets Crochet Fox Wizard](assets/cover_thumbnail_hd.png)

A 4-step, reproducible Python pipeline using Google's **Nano Banana 3** (`gemini-nano-banana-3`) and **Veo 3.1 Fast** (`veo-3.1-fast-generate-001`) to generate two character-locked handmade craft worlds (**Embroidery Samurai** + **Crochet Fox Wizard & his Crocheted Owl companion**) and merge them with an 8-second crossover bridge into one continuous **98-second mixed-media AI stop-motion video**, orchestrated and edited end-to-end with **Google Antigravity** + FFmpeg.

- **Watch the 98s Film on YouTube:** https://youtu.be/a90T_H6QGUQ
- **Read the Full Tutorial on DEV.to (GDE):** https://dev.to/gde/embroidery-samurai-meets-crochet-fox-wizard-building-a-98-second-mixed-media-ai-animation-with-35n0
- **Read on Medium:** https://medium.com/@robinamirbahar/embroidery-samurai-meets-crochet-fox-wizard-building-a-98-second-mixed-media-ai-animation-with-6ddce92748f4

---

## Visual Pipeline

| Piece | Character Sheet (`gemini-nano-banana-3`) | Hero First Frame (`gemini-nano-banana-3`) |
| :--- | :---: | :---: |
| **Piece 1: Embroidery Samurai (60s)** | ![Samurai Character Sheet](assets/samurai_character_sheet.jpg) | ![Samurai First Frame](assets/samurai_first_frame.jpg) |
| **Piece 2: Crochet Fox Wizard (30s)** | ![Fox Wizard Character Sheet](assets/fox_wizard_character_sheet.png) | ![Fox Wizard First Frame](assets/fox_wizard_first_frame.png) |

---

## Repository Structure

```text
embroidery-samurai-nano-banana-veo/
├── assets/
│   ├── cover_thumbnail_hd.png          # 2K 16:9 YouTube & article cover
│   ├── samurai_character_sheet.jpg     # Piece 1 character reference sheet
│   ├── samurai_first_frame.jpg         # Piece 1 hero first frame
│   ├── fox_wizard_character_sheet.png  # Piece 2 character reference sheet
│   ├── fox_wizard_first_frame.png      # Piece 2 hero first frame
│   └── veo_31_fast_vertex_studio.jpg   # Vertex AI Studio Veo 3.1 Fast setup
├── generate_samurai_assets.py          # Nano Banana 3 image generation (Samurai)
├── generate_samurai_video.py           # Veo 3.1 Fast image-to-video (Samurai)
├── generate_fox_wizard_assets.py       # Nano Banana 3 image generation (Fox Wizard)
├── generate_fox_wizard_video.py        # Veo 3.1 Fast 30s chained render (Fox Wizard)
└── create_crossover.py                 # 8s starry-yarn portal bridge + 98s FFmpeg merge
```

---

## Quickstart

```bash
pip install google-genai python-dotenv imageio-ffmpeg
```

1. **Generate Character Sheets & Hero First Frames (`gemini-nano-banana-3`):**
   ```bash
   python generate_samurai_assets.py
   python generate_fox_wizard_assets.py
   ```

2. **Render Chained 8s Clips with Veo 3.1 Fast (`veo-3.1-fast-generate-001` on Vertex AI):**
   ```bash
   python generate_samurai_video.py
   python generate_fox_wizard_video.py
   ```

3. **Render the 8s Crossover Bridge & Merge the Full 98s Film:**
   ```bash
   python create_crossover.py
   ```

---

## Official Documentation

- [Google Gemini API Docs](https://ai.google.dev/gemini-api/docs)
- [Nano Banana 3 in Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-nano-banana-3)
- [Vertex AI Veo Video Generation](https://cloud.google.com/vertex-ai/generative-ai/docs/video/overview)

---

*Created by **Robina Mirbahar** (Google Developer Expert in AI & Cloud).*  
*Disclosure: Google Cloud credits were provided for this project through the Google Developer Experts (GDE) program.*

---

⭐ Star this repo if you found it useful! 🐛 Found a bug? [Report it here](https://github.com/RobinaMirbahar/embroidery-samurai-nano-banana-veo/issues)
