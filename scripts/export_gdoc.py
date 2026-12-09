#!/usr/bin/env python3
"""Convert Markdown into Google-Docs-ready styled HTML, DOCX, and macOS rich clipboard."""

from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

THEMES = {
    "blue": {
        "h1": "#1A1A1A",
        "h2": "#1A73E8",
        "h3": "#3C4043",
        "link": "#1155CC",
        "h1_border": "#E8EAED",
        "th_bg": "#F1F3F4",
        "note_bg": "#EEF4FF",
        "note_border": "#1A73E8",
        "note_title": "#174EA6",
    },
    "slate": {
        "h1": "#1E293B",
        "h2": "#334155",
        "h3": "#475569",
        "link": "#0F4C81",
        "h1_border": "#CBD5E1",
        "th_bg": "#F1F5F9",
        "note_bg": "#F8FAFC",
        "note_border": "#475569",
        "note_title": "#1E293B",
    },
    "emerald": {
        "h1": "#143D2B",
        "h2": "#137333",
        "h3": "#2E5A44",
        "link": "#137333",
        "h1_border": "#CEEAD6",
        "th_bg": "#E6F4EA",
        "note_bg": "#E6F4EA",
        "note_border": "#1E8E3E",
        "note_title": "#137333",
    },
    "warm": {
        "h1": "#3E2723",
        "h2": "#B45309",
        "h3": "#5D4037",
        "link": "#B45309",
        "h1_border": "#FDE68A",
        "th_bg": "#FEF3C7",
        "note_bg": "#FFFBEB",
        "note_border": "#D97706",
        "note_title": "#92400E",
    },
    "mono": {
        "h1": "#111827",
        "h2": "#1F2937",
        "h3": "#4B5563",
        "link": "#111827",
        "h1_border": "#D1D5DB",
        "th_bg": "#F3F4F6",
        "note_bg": "#F9FAFB",
        "note_border": "#374151",
        "note_title": "#111827",
    },
}

SCALES = {
    "compact": {"body": "10pt", "h1": "18pt", "h2": "13.5pt", "h3": "11.5pt", "table": "9.5pt", "code": "9pt", "lh": "1.42"},
    "standard": {"body": "11pt", "h1": "22pt", "h2": "16pt", "h3": "13pt", "table": "10.5pt", "code": "9.5pt", "lh": "1.5"},
    "editorial": {"body": "11.5pt", "h1": "26pt", "h2": "18pt", "h3": "14pt", "table": "10.5pt", "code": "10pt", "lh": "1.6"},
}

CALLOUT_STYLES = {
    "NOTE": {"bg": "#EEF4FF", "border": "#1A73E8", "title_color": "#174EA6", "label": "Note"},
    "TIP": {"bg": "#E6F4EA", "border": "#1E8E3E", "title_color": "#137333", "label": "Tip"},
    "IMPORTANT": {"bg": "#F3E8FD", "border": "#8430CE", "title_color": "#681DA8", "label": "Important"},
    "WARNING": {"bg": "#FEF7E0", "border": "#F9AB00", "title_color": "#B06000", "label": "Warning"},
    "CAUTION": {"bg": "#FCE8E6", "border": "#D93025", "title_color": "#A50E0E", "label": "Caution"},
}


def build_css(theme: str = "blue", accent_color: str | None = None, font: str = "Arial", scale: str = "standard") -> str:
    """Build Google-Docs-compatible CSS for the chosen theme, font, and proportional scale."""
    palette = dict(THEMES.get(theme, THEMES["blue"]))
    if accent_color:
        palette["h2"] = accent_color
        palette["link"] = accent_color
        palette["note_border"] = accent_color
    sz = SCALES.get(scale, SCALES["standard"])
    return f"""
body {{
  font-family: "{font}", Arial, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  font-size: {sz["body"]};
  line-height: {sz["lh"]};
  color: #202124;
  max-width: 780px;
  margin: 0 auto;
}}
h1 {{
  font-size: {sz["h1"]};
  font-weight: 700;
  color: {palette["h1"]};
  margin-top: 0;
  margin-bottom: 8pt;
  border-bottom: 2px solid {palette["h1_border"]};
  padding-bottom: 6pt;
}}
h2 {{
  font-size: {sz["h2"]};
  font-weight: 700;
  color: {palette["h2"]};
  margin-top: 20pt;
  margin-bottom: 6pt;
}}
h3 {{
  font-size: {sz["h3"]};
  font-weight: 700;
  color: {palette["h3"]};
  margin-top: 14pt;
  margin-bottom: 4pt;
}}
p {{
  margin-top: 0;
  margin-bottom: 8pt;
}}
ul, ol {{
  margin-top: 2pt;
  margin-bottom: 10pt;
  padding-left: 20pt;
}}
li {{
  margin-bottom: 4pt;
}}
a {{
  color: {palette["link"]};
  text-decoration: underline;
}}
hr {{
  border: none;
  border-top: 1px solid #DADCE0;
  margin: 16pt 0;
}}
table {{
  border-collapse: collapse;
  width: 100%;
  margin: 12pt 0;
  font-size: {sz["table"]};
}}
th {{
  background-color: {palette["th_bg"]};
  color: #202124;
  font-weight: 700;
  text-align: left;
  padding: 8pt 10pt;
  border: 1px solid #DADCE0;
}}
td {{
  padding: 7pt 10pt;
  border: 1px solid #DADCE0;
  vertical-align: top;
}}
code {{
  font-family: "Roboto Mono", Menlo, Consolas, monospace;
  font-size: {sz["code"]};
  background-color: #F1F3F4;
  padding: 1pt 4pt;
  border-radius: 3px;
}}
pre {{
  font-family: "Roboto Mono", Menlo, Consolas, monospace;
  font-size: {sz["code"]};
  background-color: #F8F9FA;
  border: 1px solid #DADCE0;
  padding: 10pt 12pt;
  margin: 10pt 0;
  white-space: pre-wrap;
}}
pre code {{
  background-color: transparent;
  padding: 0;
}}
blockquote {{
  border-left: 3pt solid #DADCE0;
  margin: 10pt 0;
  padding: 4pt 12pt;
  color: #5F6368;
}}
"""

ALERT_RE = re.compile(
    r"<blockquote>\s*<p>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(?:<br\s*/?>|\n)?(.*?)</p>(.*?)</blockquote>",
    re.DOTALL | re.IGNORECASE,
)


def _render_callouts(body_html: str) -> str:
    """Convert GitHub-style alert blockquotes into Google-Docs-friendly callout tables."""

    def replace(match: re.Match[str]) -> str:
        kind = match.group(1).upper()
        first_para = match.group(2).strip()
        rest = match.group(3).strip()
        style = CALLOUT_STYLES[kind]
        inner = f"<p style=\"margin:0 0 4pt 0;\">{first_para}</p>" if first_para else ""
        if rest:
            inner += rest
        return (
            f'<table style="width:100%;border-collapse:collapse;margin:10pt 0;">'
            f'<tr><td style="background-color:{style["bg"]};'
            f'border:1px solid {style["bg"]};border-left:4pt solid {style["border"]};'
            f'padding:10pt 12pt;">'
            f'<p style="margin:0 0 4pt 0;font-weight:700;color:{style["title_color"]};">'
            f'{style["label"]}</p>{inner}</td></tr></table>'
        )

    return ALERT_RE.sub(replace, body_html)


def _md_to_html_fragment(md_text: str) -> str:
    pandoc = shutil.which("pandoc")
    if not pandoc:
        raise RuntimeError("pandoc is required to convert Markdown. Install with: brew install pandoc")
    proc = subprocess.run(
        [pandoc, "-f", "gfm", "-t", "html5", "--wrap=none"],
        input=md_text,
        text=True,
        capture_output=True,
        check=True,
    )
    return _render_callouts(proc.stdout)


def build_styled_html(
    md_path: Path,
    title: str | None = None,
    theme: str = "blue",
    accent_color: str | None = None,
    font: str = "Arial",
    scale: str = "standard",
) -> str:
    """Return a full standalone HTML document styled for Google Docs import/paste."""
    md_text = md_path.read_text(encoding="utf-8")
    doc_title = title or md_path.stem.replace("-", " ").replace("_", " ").title()
    body = _md_to_html_fragment(md_text)
    css = build_css(theme=theme, accent_color=accent_color, font=font, scale=scale)
    return (
        "<!DOCTYPE html>\n"
        "<html lang=\"en\">\n"
        "<head>\n"
        "<meta charset=\"utf-8\">\n"
        f"<title>{html.escape(doc_title)}</title>\n"
        f"<style>{css}</style>\n"
        "</head>\n"
        "<body>\n"
        f"{body}\n"
        "</body>\n"
        "</html>\n"
    )


def export_docx(html_path: Path, docx_path: Path) -> None:
    """Convert styled HTML to DOCX using pandoc or macOS textutil."""
    pandoc = shutil.which("pandoc")
    if pandoc:
        subprocess.run([pandoc, str(html_path), "-o", str(docx_path)], check=True)
        return
    textutil = shutil.which("textutil")
    if textutil:
        subprocess.run(
            [textutil, "-convert", "docx", str(html_path), "-output", str(docx_path)],
            check=True,
        )
        return
    raise RuntimeError("Neither pandoc nor textutil found to create DOCX.")


def copy_to_clipboard(html_path: Path) -> bool:
    """Copy styled HTML as rich text (RTF) to macOS clipboard via textutil + pbcopy."""
    textutil = shutil.which("textutil")
    pbcopy = shutil.which("pbcopy")
    if not (textutil and pbcopy):
        print(
            "Clipboard skipped: macOS textutil/pbcopy not available; upload the .docx or .html to Google Drive.",
            file=sys.stderr,
        )
        return False
    rtf = subprocess.run(
        [textutil, "-convert", "rtf", "-stdout", str(html_path)],
        capture_output=True,
        check=True,
    )
    subprocess.run([pbcopy], input=rtf.stdout, check=True)
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Export Markdown to Google-Docs-ready HTML, DOCX, and clipboard.")
    parser.add_argument("input", type=Path, help="Input Markdown file")
    parser.add_argument("--outdir", type=Path, default=None, help="Output directory (defaults to input parent)")
    parser.add_argument("--title", type=str, default=None, help="Document title")
    parser.add_argument("--theme", choices=sorted(THEMES.keys()), default="blue", help="Color theme")
    parser.add_argument("--accent-color", type=str, default=None, help="Custom hex accent color (e.g. #1A73E8)")
    parser.add_argument("--font", type=str, default="Arial", help="Primary font family (e.g. Arial, Georgia, Inter)")
    parser.add_argument("--scale", choices=sorted(SCALES.keys()), default="standard", help="Proportional size scale")
    parser.add_argument("--clipboard", action="store_true", help="Copy rich text to macOS clipboard")
    parser.add_argument("--no-docx", action="store_true", help="Skip DOCX generation")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        return 1

    outdir = args.outdir or args.input.parent
    outdir.mkdir(parents=True, exist_ok=True)
    stem = args.input.stem

    html_path = outdir / f"{stem}.html"
    html_doc = build_styled_html(
        args.input,
        title=args.title,
        theme=args.theme,
        accent_color=args.accent_color,
        font=args.font,
        scale=args.scale,
    )
    html_path.write_text(html_doc, encoding="utf-8")
    print(f"HTML: {html_path}")

    if not args.no_docx:
        docx_path = outdir / f"{stem}.docx"
        export_docx(html_path, docx_path)
        print(f"DOCX: {docx_path}")

    if args.clipboard:
        if copy_to_clipboard(html_path):
            print("Clipboard: Rich text copied (Cmd+V into Google Docs)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
