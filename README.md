# gdoc-skill

An open, agent-agnostic **Agent Skill** (`SKILL.md`) for authoring, formatting, and publishing polished **Google Docs (Google Drive documents)**—such as client proposals, technical reports, PRDs, RFCs, and executive briefs—directly from any AI agent.

> **Purpose:** Unlike generic Markdown or scratchpad skills, `gdoc-skill` is built specifically to produce **formatted Google Drive deliverables** with executive typography, shaded callouts, clean tables, and direct Google Drive publishing or one-paste export.

## Compatibility

Follows the standard `SKILL.md` Agent Skills spec and works with any skill-capable AI agent:
- **Shared Agents (`~/.agents/skills/gdoc`)** — Antigravity, Codex, OpenCode, etc.
- **Claude Code (`~/.claude/skills/gdoc` or `.claude/skills/gdoc`)**
- **Cursor / Project-local (`.agents/skills/gdoc`)**
- **Antigravity / Gemini CLI (`~/.gemini/antigravity-cli/skills/gdoc`)**

## Installation

### Option 1: `skills` CLI (recommended)
```bash
npx skills add Jatinbhardwaj-093/gdoc-skill
```

### Option 2: `git clone`
Clone into your agent's global or project-local skills folder:

```bash
# Global (shared across agents)
git clone https://github.com/Jatinbhardwaj-093/gdoc-skill.git ~/.agents/skills/gdoc

# Claude Code
git clone https://github.com/Jatinbhardwaj-093/gdoc-skill.git ~/.claude/skills/gdoc

# Project-local
git clone https://github.com/Jatinbhardwaj-093/gdoc-skill.git .agents/skills/gdoc
```

## Prerequisites

- **Required for export**: Python 3.10+ and [`pandoc`](https://pandoc.org/installing.html) (`brew install pandoc` on macOS, `apt install pandoc` on Ubuntu/Debian).
- **Direct Google Drive publishing (recommended)**:
  1. Enable **Google Drive API** in [Google Cloud Console](https://console.cloud.google.com/apis/library/drive.googleapis.com) and create an **OAuth 2.0 Client ID (Desktop app)** JSON.
  2. Run the one-time setup command (installs deps, stores credentials locally in `~/.config/gdoc/`, and opens browser sign-in):
     ```bash
     python3 scripts/gdoc_api.py setup --install-deps --credentials ~/Downloads/client_secret_*.json
     ```

## Usage

Once installed, ask your AI agent things like:
- *"Create a Google Doc proposal for migrating our auth service."*
- *"Write a Q4 engineering report as a formatted gdoc."*
- *"Draft a PRD for feature X and publish it to Google Drive."*

Or run the scripts directly:

```bash
# 1. Export Google-Docs-styled HTML + DOCX (+ macOS rich clipboard for Cmd+V)
python3 scripts/export_gdoc.py proposal.md --outdir ./out --clipboard

# 2. Check Google Drive API readiness
python3 scripts/gdoc_api.py --check

# 3. Publish directly to Google Drive as a native Google Doc
python3 scripts/gdoc_api.py publish proposal.md --title "Project Proposal"
```

## Repository Structure

```text
gdoc-skill/
├── SKILL.md                      # Main agent instructions
├── references/
│   └── formatting_guide.md       # Google Docs layout, callouts, tables & templates
├── scripts/
│   ├── export_gdoc.py            # Markdown -> styled HTML, DOCX, & rich clipboard
│   └── gdoc_api.py               # Direct Google Drive / Google Docs publisher
├── requirements.txt              # Optional Google Drive API Python deps
└── LICENSE                       # MIT License
```

## License

MIT — see [LICENSE](./LICENSE).
