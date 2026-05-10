# Tachighost 👻

Tachighost is an agentic image privacy skill for Codex and Web GPT agents.

It helps agents clean user-provided images by removing hidden metadata, AI-generation traces, EXIF/GPS data, C2PA/Content Credentials, embedded prompts, PNG text chunks, and visible AI watermark artifacts.

Tachighost is built for privacy-first workflows where users want images cleaned locally or inside a trusted agent environment before sharing, publishing, or archiving them.

Inspired by the idea of fusing browser-first metadata removal with AI watermark cleanup, Tachighost gives agents a repeatable workflow for image sanitization instead of making them improvise file-cleaning logic every time.

## What It Does

- Strips EXIF, IPTC, XMP, and C2PA metadata from images
- Removes embedded AI-generation prompts and PNG text chunks
- Cleans visible AI watermark artifacts (e.g., Gemini sparkle)
- Supports JPEG, PNG, TIFF, HEIC, and AVIF formats
- Runs locally inside the agent environment — no external services

## Usage

For Codex and Web GPT agents, trigger this skill when a user asks to clean images or remove metadata, content credentials, or AI watermarks.

```bash
python clean_images.py --input photo.jpg avatar.png --output-dir ./out --remove-watermark
```

## Files

| File | Purpose |
|------|---------|
| `SKILL.md` | Skill definition and workflow for agents |
| `clean_images.py` | Core script for metadata stripping and watermark removal |
| `requirements.txt` | Python dependencies (`pillow>=9.0.0`) |

## Install

```bash
pip install -r requirements.txt
```

## License

MIT
