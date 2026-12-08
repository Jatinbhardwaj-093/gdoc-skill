# Google Docs Formatting Guide

Standards for writing clean, scannable, visually polished Google Docs.

## 1. Document Header & Metadata Block

Start every formal doc with:
- **Title** (`# Title` -> H1 / Google Docs Title style)
- **Subtitle or 1-line TL;DR** directly below title
- **Metadata Table** (2-column compact table or key-value block):
  - Author, Date, Status (`Draft` / `In Review` / `Approved`), Reviewers / Audience

## 2. Visual Hierarchy & Spacing

- **Never use walls of text**: Keep paragraphs to 2–4 lines max.
- **Heading discipline**:
  - `#` Document Title (once at top)
  - `##` Major Sections (numbered if sequential: `1. Context`, `2. Proposal`)
  - `###` Subsections
  - Avoid `####` or deeper unless writing a dense reference spec.
- **Lists**:
  - Use bullet lists for unordered items with **bold lead-ins**:
    `- **Latency**: Reduced p99 from 420ms to 110ms.`
  - Use numbered lists only for sequential steps or ranked priorities.
- **Horizontal rules (`---`)**: Use sparingly between major parts (e.g., after Executive Summary or before Appendix).

## 3. High-Signal Elements

### Callout Boxes
Use GitHub-style alerts in Markdown; `export_gdoc.py` renders them as shaded
Google-Docs-compatible callout boxes with a colored left border:
- `> [!NOTE]` — Blue accent: context, definitions, scope
- `> [!TIP]` — Green accent: recommendations, best practices
- `> [!IMPORTANT]` — Purple/indigo accent: key decisions, TL;DR, sign-off items
- `> [!WARNING]` — Amber/red accent: risks, breaking changes, blockers

### Tables
Use tables for comparisons, timelines, owners/RACI, metrics, and trade-offs:
- Keep headers short and bold.
- Align numbers right or keep cells concise (avoid multi-paragraph table cells).
- `export_gdoc.py` styles header rows with a soft tint and crisp 1px borders.

### Code & Commands
- Inline code: `` `symbol_name` `` (rendered with light pill background).
- Code blocks: Fenced with language tag (rendered in monospace with subtle `#F6F8FA` background and border).

## 4. Document Templates by Type

### Design Doc / RFC
1. Metadata table (Author, Status, Date, Reviewers)
2. **TL;DR / Executive Summary** (inside `> [!IMPORTANT]` or 3 bullets)
3. **Context & Problem Statement**
4. **Goals & Non-Goals** (side-by-side table or two short lists)
5. **Proposed Architecture / Solution**
6. **Alternatives Considered** (comparison table: Option, Pros, Cons, Verdict)
7. **Risks, Security & Rollout Plan**
8. **Open Questions**

### PRD (Product Requirements Doc)
1. Metadata table
2. **Problem & Opportunity**
3. **Target Users & Use Cases**
4. **Requirements** (table: ID, Requirement, Priority `P0/P1/P2`, Acceptance Criteria)
5. **Success Metrics** (table: Metric, Baseline, Target)
6. **Milestones & Dependencies**

### Meeting Notes
1. Metadata (Date, Attendees, Facilitator)
2. **Agenda**
3. **Key Decisions** (`> [!IMPORTANT]`)
4. **Discussion Summary**
5. **Action Items** (table: Action, Owner, Due Date, Status)
