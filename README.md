# gdoc-skill

Antigravity skill to draft, format, and publish polished Google Docs.

## Features
- **Formatting Guide** (`references/formatting_guide.md`): Layout standards, metadata blocks, callout boxes, comparison tables, and templates (RFC, PRD, Meeting Notes).
- **Rich Local Export** (`scripts/export_gdoc.py`): Converts Markdown (with GFM tables and GitHub alerts) to Google-Docs-styled HTML, DOCX (`pandoc`), and macOS rich clipboard (`Cmd+V` directly into Google Docs).
- **Direct Google Docs API** (`scripts/gdoc_api.py`): Publishes `.md` or `.html` directly to Google Drive as a native Google Doc when OAuth credentials are configured.

## Installation

Clone into `~/.gemini/antigravity-cli/skills/gdoc`:

```bash
git clone https://github.com/Jatinbhardwaj-093/gdoc-skill.git ~/.gemini/antigravity-cli/skills/gdoc
```

## Quick Usage

```bash
# Export HTML + DOCX + copy rich text to macOS clipboard
python3 ~/.gemini/antigravity-cli/skills/gdoc/scripts/export_gdoc.py doc.md --clipboard

# Check Google Docs API readiness
python3 ~/.gemini/antigravity-cli/skills/gdoc/scripts/gdoc_api.py --check
```
