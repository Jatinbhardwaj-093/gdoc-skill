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

3. **Deliver via 3-Tier Publishing Flow**
   Choose the highest-fidelity available tier automatically (never block the
   user on an auth wall if they just want a document now):

   - **Tier 1 (Connected Google Docs / Drive MCP Server):**
     If the active agent already has a Google Docs or Google Drive MCP tool
     connected, use it to create the document directly and return the Google Doc
     URL. *(Note: if the MCP tool only accepts plain text and drops custom
     themes/callouts, prefer Tier 2 when configured.)*

   - **Tier 2 (Built-in `gdoc_api.py` OAuth — Full Styling Fidelity):**
     Check readiness (use active `.venv` Python if available):
     ```bash
     python3 scripts/gdoc_api.py --check
     ```
     If ready, publish directly to Google Drive as a native Google Doc with full
     theme, font, callout, and table styling:
     ```bash
     python3 scripts/gdoc_api.py publish report.md \
       --title "Q4 Architecture Proposal" \
       --theme blue --font Arial --scale standard --open
     ```

   - **Tier 3 (Zero-Setup Instant Export + Setup Offer):**
     If neither MCP nor `gdoc_api.py` is configured yet, immediately export
     `.docx`, `.html`, and copy rich text to the clipboard so the user gets
     their formatted document right away:
     ```bash
     python3 scripts/export_gdoc.py report.md \
       --outdir ./gdoc_out --theme blue --font Arial --scale standard --clipboard
     ```
     Then tell the user:
     - Rich text is in their clipboard (open a blank Google Doc and press
       `Cmd+V`) and `.docx` is ready to upload to Google Drive.
     - Offer 1-time direct Google Drive setup for next time: connect a Google
       Drive/Docs MCP server or run `python3 scripts/gdoc_api.py setup --install-deps --credentials <path-to-client-secret.json>`.

4. **Verify Deliverable**
   - Confirm no em dashes or AI-giveaway phrasing slipped into the final draft.
   - Confirm the Google Drive URL (if published) or verify the generated `.docx`
     and `.html` files exist and report their exact paths.
