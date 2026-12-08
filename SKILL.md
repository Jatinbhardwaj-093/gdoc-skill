---
name: gdoc
description: >-
  Create polished, executive-ready Google Docs (Google Drive documents) such as
  proposals, reports, PRDs, RFCs, design docs, and briefs directly from an AI
  agent. Publishes natively to Google Drive via API when configured, or exports
  Google-Docs-formatted DOCX, HTML, and rich clipboard text for instant paste
  or upload. Not for plain local notes or scratch buffers—specifically for
  producing formatted Google Drive deliverables.
---

# Google Doc (`gdoc`) Skill

Enable any AI agent to author, format, and deliver publication-grade **Google
Docs in Google Drive**—such as client proposals, technical reports, PRDs, RFCs,
executive briefs, and meeting summaries.

> Resolve all relative paths (`references/...`, `scripts/...`) against the
> directory containing this `SKILL.md` file.

## Workflow

1. **Clarify Deliverable & Structure**
   - Confirm the Google Drive deliverable type: Proposal, Report, PRD, RFC /
     Design Doc, Executive Brief, or Meeting Notes.
   - Follow [references/formatting_guide.md](./references/formatting_guide.md)
     for hierarchy, metadata tables, callout boxes, comparison tables, and
     spacing.
   - Draft the document in Markdown first (in the workspace or temp directory).

2. **Check Google Drive Publishing Mode**
   - Run the API readiness check (from this skill's directory):
     ```bash
     python3 scripts/gdoc_api.py --check
     ```
   - **If API ready**: publish directly to Google Drive as a native Google Doc
     and return the clickable `https://docs.google.com/document/d/.../edit` URL.
   - **If API not configured**: export Google-Docs-tuned HTML, `.docx`, and
     rich clipboard text using `scripts/export_gdoc.py` so the user can
     immediately `Cmd+V` into a blank Google Doc or upload the `.docx` to Google
     Drive -> *Open with Google Docs*.
   - If the user wants direct Google Drive creation, share the setup steps from:
     ```bash
     python3 scripts/gdoc_api.py --setup-help
     ```

3. **Publish or Export**
   - **Direct Google Drive publish (preferred when configured):**
     ```bash
     python3 scripts/gdoc_api.py publish report.md --title "Q4 Architecture Proposal"
     ```
     (`gdoc_api.py` automatically applies the Google Docs HTML styling before
     uploading to Google Drive as `application/vnd.google-apps.document`.)
   - **Local Google Docs export + rich clipboard:**
     ```bash
     python3 scripts/export_gdoc.py report.md --outdir ./gdoc_out --clipboard
     ```
     Outputs:
     - `report.html`: Styled HTML tuned for Google Docs import
     - `report.docx`: Word document ready for Google Drive -> *Open with Google Docs*
     - Clipboard (macOS): Rich RTF copied via `pbcopy` for direct `Cmd+V` into Google Docs

4. **Verify Deliverable**
   - Confirm the Google Drive URL (if published) or verify the generated `.docx`
     and `.html` files exist and report their exact paths.
