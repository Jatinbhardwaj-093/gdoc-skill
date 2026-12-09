# Google Docs Formatting & Writing Guide

Standards for writing natural, readable, visually clean Google Docs.

## 1. Human Writing Style (No AI Giveaways)

Write like a sharp human colleague, not a language model:

- **No em dashes (`—`)**: Never use em dashes. Use commas, periods, colons, or parentheses instead.
- **No jargon or fluff**: Cut buzzwords like *leverage, synergy, delve, streamline, holistic, robust, seamless, paradigm, game-changer, utilize, foster, landscape*. Say *use, help, combine, clear, reliable*.
- **No AI filler phrases**: Avoid *"It is important to note that"*, *"In today's fast-paced world"*, *"In conclusion"*, *"Not only X, but also Y"*, *"Let's dive in"*.
- **Vary sentence rhythm**: Mix short direct sentences with medium ones. Do not force every bullet point into the `**Bold Label**: Explanation` pattern.
- **Plain, concrete language**: State facts, numbers, and decisions directly.

## 2. Theme, Colors & Typography Choices

Before generating the final doc, offer the user quick style choices (or accept a reference doc/example they provide to match):

### Color Themes (`--theme`)
- `blue` (default): Classic Google Blue (`#1A73E8` headings, `#EEF4FF` note tint)
- `slate`: Executive Charcoal (`#2C3E50` headings, `#F4F6F8` note tint)
- `emerald`: Forest Green (`#137333` headings, `#E6F4EA` note tint)
- `warm`: Terracotta / Amber (`#B45309` headings, `#FEF7E0` note tint)
- `mono`: Minimal Black & Gray (`#111827` headings, `#F3F4F6` note tint)
- Custom: User can specify any hex color (`--accent-color "#RRGGBB"`).

### Font & Proportional Sizing (`--font`, `--scale`)
- **Fonts**: `Arial` (clean default), `Georgia` (editorial/serif), `Inter` or `Roboto` (modern sans), or any custom font family.
- **Proportional scales**:
  - `compact`: Body `10pt`, H1 `18pt`, H2 `13.5pt`, H3 `11.5pt` (dense specs, one-pagers)
  - `standard` (default): Body `11pt`, H1 `22pt`, H2 `16pt`, H3 `13pt` (proposals, reports, PRDs)
  - `editorial`: Body `11.5pt`, H1 `26pt`, H2 `18pt`, H3 `14pt` (whitepapers, executive briefs)

## 3. Document Header & Simple Details

Start formal docs with:
- **Title** (`# Title`)
- **1-line summary or subtitle** right below the title
- **Simple metadata as plain lines** (not a table):
  - Example:
    `Author: Jane Doe | Date: Dec 2026 | Status: Draft`
    or a short 2-3 line block.

## 4. When to Use Tables (and When Not To)

- **Do NOT use tables for simple details**: About Me, author info, category/tags, short contact details, or 2-3 simple key-value items belong in plain paragraphs or clean bullet lists.
- **DO use tables for technical or descriptive data**:
  - Architecture / option comparisons (Option, Pros, Cons, Cost, Verdict)
  - API specs, schemas, or configuration matrices
  - Detailed timelines, milestones, or RACI ownership with descriptions
  - Benchmarks, metrics, and multi-column test results

## 5. High-Signal Elements

### Callout Boxes
Use GitHub-style alerts in Markdown; `export_gdoc.py` renders them as shaded Google-Docs-compatible callout boxes with a left accent border:
- `> [!NOTE]` — Context, definitions, scope
- `> [!TIP]` — Recommendations, practical tips
- `> [!IMPORTANT]` — Key decisions, summary, sign-off items
- `> [!WARNING]` — Risks, breaking changes, blockers

### Code & Commands
- Inline code: `` `symbol_name` ``
- Code blocks: Fenced with language tag (rendered in monospace with subtle light gray background and border).

## 6. Templates by Document Type

### Proposal / Report
1. Title + plain metadata line (Author, Date, Client/Team, Status)
2. **Summary** (2-4 plain sentences or `> [!IMPORTANT]`)
3. **Background & Problem**
4. **Proposed Approach**
5. **Options / Trade-offs** (table if comparing multiple technical options)
6. **Timeline & Next Steps**

### PRD (Product Requirements Doc)
1. Title + plain metadata line
2. **Problem & Goal**
3. **Users & Scenarios** (plain prose or bullets, no table)
4. **Requirements** (table: ID, Requirement, Priority, Acceptance Criteria)
5. **Metrics & Risks**

### About / Profile / Category Overview
1. Title
2. **Overview** (natural paragraphs, no table)
3. **Focus Areas / Categories** (clean headings or plain bullets, no table)
4. **Highlights** (short concrete examples)
