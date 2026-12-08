---
name: gdoc
description: >-
  Write, structure, and format polished Google Docs. Use when the user asks to
  create, draft, format, or publish a Google Doc (gdoc), design doc, RFC, PRD,
  meeting notes, or report for Google Docs. Supports direct Google Docs API
  creation when configured, plus rich clipboard/HTML/DOCX export for instant
  formatted paste or Drive upload.
---

# Google Doc (`gdoc`) Skill

Create executive-ready, cleanly formatted Google Docs from user prompts or local
Markdown files.

## Workflow

1. **Clarify & Structure**
   - Identify document type: PRD, RFC/Design Doc, Executive Brief, Meeting Notes,
     Runbook, or General Report.
   - Follow [formatting_guide.md](./references/formatting_guide.md) for layout,
     hierarchy, callouts, tables, and visual rhythm.
   - Draft the content in Markdown first (e.g. `<doc_slug>.md` or in scratch dir
     if temporary).

2. **Check Publishing Mode**
   - Run `python3 ~/.gemini/antigravity-cli/skills/gdoc/scripts/gdoc_api.py --check`
     to see if Google Docs OAuth credentials and Python packages are configured.
   - **If API ready**: publish directly to Google Docs with `gdoc_api.py` and
     return the clickable Google Docs URL.
   - **If API not configured**: export styled HTML, DOCX, and copy rich text to
     the macOS clipboard with `export_gdoc.py` so the user can immediately
     `Cmd+V` into a blank Google Doc or upload the `.docx` to Google Drive.
   - If the user wants to set up direct API publishing, guide them through the
     setup steps in `gdoc_api.py --setup-help`.

3. **Export / Publish**
   - **Local rich export + clipboard (always works on macOS):**
     ```bash
     python3 ~/.gemini/antigravity-cli/skills/gdoc/scripts/export_gdoc.py \
       input.md --outdir ./gdoc_out --clipboard
     ```
     Outputs:
     - `input.html`: Google-Docs-tuned styled HTML
     - `input.docx`: Clean Word document ready for Drive -> Open with Google Docs
     - Clipboard: Rich RTF copied via `pbcopy` for direct `Cmd+V` into Google Docs
   - **Direct Google Docs API publish:**
     ```bash
     python3 ~/.gemini/antigravity-cli/skills/gdoc/scripts/gdoc_api.py \
       publish input.html --title "Document Title"
     ```
     (Accepts `.md` directly too — converts via `export_gdoc.py` styling before
     uploading to Drive as a native Google Doc.)

4. **Verify Output**
   - Confirm output file paths exist and report the exact Google Doc URL (if
     published) or clipboard/DOCX/HTML paths (if exported locally).
