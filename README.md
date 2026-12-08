# gdoc-skill

An agent-agnostic **Agent Skill** (`SKILL.md`) for authoring, formatting, and publishing polished **Google Docs (Google Drive documents)**—such as proposals, technical reports, PRDs, RFCs, and executive briefs—directly from any AI coding or productivity agent.

> **Purpose:** Unlike generic Markdown/scratchpad skills, `gdoc-skill` is built specifically to produce **formatted Google Drive deliverables** with executive typography, shaded callouts, clean tables, and direct Google Drive publishing or one-paste export.

## Compatibility

Follows the standard `SKILL.md` Agent Skills convention and works across any skill-capable agent, including:
- **Antigravity / Gemini CLI** (`~/.gemini/antigravity-cli/skills/gdoc`)
- **Cross-agent shared directory** (`~/.agents/skills/gdoc`)
- **Claude Code** (`~/.claude/skills/gdoc` or `.claude/skills/gdoc`)
- **Codex / Cursor / Project-local** (`.agents/skills/gdoc`)

## Features
- **Google Docs Formatting Guide** (`references/formatting_guide.md`): Layout standards, metadata blocks, callout boxes (`NOTE`, `TIP`, `IMPORTANT`, `WARNING`), comparison tables, and templates (Proposal/RFC, PRD, Meeting Notes).
- **Direct Google Drive Publisher** (`scripts/gdoc_api.py`): Uploads `.md` or `.html` directly to Google Drive as a native Google Doc (`application/vnd.google-apps.document`) and returns the shareable edit URL.
- **Rich Export & Clipboard** (`scripts/export_gdoc.py`): Converts Markdown (with GFM tables and GitHub alerts) to Google-Docs-styled HTML, `.docx` (via `pandoc`), and macOS rich clipboard (`Cmd+V` directly into Google Docs).

## Installation

Clone into your agent's skills directory (example using the shared `~/.agents/skills/` path):

```bash
git clone https://github.com/Jatinbhardwaj-093/gdoc-skill.git ~/.agents/skills/gdoc
```

Or project-local:

```bash
git clone https://github.com/Jatinbhardwaj-093/gdoc-skill.git .agents/skills/gdoc
```

## Quick Usage

```bash
# Export styled HTML + DOCX + copy rich text to macOS clipboard
python3 scripts/export_gdoc.py proposal.md --clipboard

# Check Google Drive API readiness
python3 scripts/gdoc_api.py --check

# Publish directly to Google Drive as a native Google Doc
python3 scripts/gdoc_api.py publish proposal.md --title "Project Proposal"
```
