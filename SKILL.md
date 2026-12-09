---
name: gdoc
description: >-
  Create polished, human-written Google Docs (Google Drive documents) such as
  proposals, reports, PRDs, RFCs, design docs, and briefs directly from an AI
  agent. Supports customizable color themes, typography, and proportional sizing
  (or matching a user-provided reference). Publishes natively to Google Drive via
  API when configured, or exports Google-Docs-formatted DOCX, HTML, and rich
  clipboard text. Not for plain local notes or scratch buffers.
---

# Google Doc (`gdoc`) Skill

Enable any AI agent to author, format, and deliver natural, publication-grade
**Google Docs in Google Drive** (proposals, technical reports, PRDs, RFCs,
executive briefs, and summaries).

> Resolve all relative paths (`references/...`, `scripts/...`) against the
> directory containing this `SKILL.md` file.

## Workflow

1. **Clarify Deliverable, Style & Preferences**
   - Confirm the deliverable type (Proposal, Report, PRD, RFC, Brief, etc.).
   - Offer the user quick customization choices before finalizing formatting, OR
     ask if they have a reference document/style to match:
     - **Theme / Color**: `blue` (default), `slate`, `emerald`, `warm`, `mono`,
       or a custom `--accent-color "#RRGGBB"`.
     - **Font & Proportional Scale**: `Arial` / `Georgia` / `Inter` / `Roboto`,
       and scale `compact`, `standard` (default), or `editorial`.
     - If the user skips or says "default", use `blue` + `Arial` + `standard`.

2. **Draft with Human Writing Rules**
   - Follow [references/formatting_guide.md](./references/formatting_guide.md)
     strictly:
     - **No em dashes (`—`)** anywhere. Use commas, periods, colons, or
       parentheses.
     - **No AI jargon or giveaways** (no *delve, leverage, synergy, holistic,
       robust, seamless, tapestry*, no *"It is important to note"*).
     - **Smart table discipline**: Never use tables for simple details like
       About Me, author/date metadata, categories, or short key-value lists.
       Use plain lines or bullets for those. Reserve tables for technical specs,
       comparisons, benchmarks, or detailed multi-column data.

3. **Check Google Drive Publishing Mode**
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

4. **Publish or Export**
   - **Direct Google Drive publish (when configured):**
     ```bash
     python3 scripts/gdoc_api.py publish report.md \
       --title "Q4 Architecture Proposal" \
       --theme blue --font Arial --scale standard
     ```
   - **Local Google Docs export + rich clipboard:**
     ```bash
     python3 scripts/export_gdoc.py report.md \
       --outdir ./gdoc_out --theme blue --font Arial --scale standard --clipboard
     ```
     Outputs:
     - `report.html`: Styled HTML tuned for Google Docs import
     - `report.docx`: Word document ready for Google Drive -> *Open with Google Docs*
     - Clipboard (macOS): Rich RTF copied via `pbcopy` for direct `Cmd+V` into Google Docs

5. **Verify Deliverable**
   - Confirm no em dashes or AI-giveaway phrasing slipped into the final draft.
   - Confirm the Google Drive URL (if published) or verify the generated `.docx`
     and `.html` files exist and report their exact paths.
