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

CALLOUT_STYLES = {
    "NOTE": {"bg": "#EEF4FF", "border": "#1A73E8", "title_color": "#174EA6", "label": "Note"},
    "TIP": {"bg": "#E6F4EA", "border": "#1E8E3E", "title_color": "#137333", "label": "Tip"},
    "IMPORTANT": {"bg": "#F3E8FD", "border": "#8430CE", "title_color": "#681DA8", "label": "Important"},
    "WARNING": {"bg": "#FEF7E0", "border": "#F9AB00", "title_color": "#B06000", "label": "Warning"},
    "CAUTION": {"bg": "#FCE8E6", "border": "#D93025", "title_color": "#A50E0E", "label": "Caution"},
}

CSS = """
body {
  font-family: Arial, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  font-size: 11pt;
  line-height: 1.5;
  color: #202124;
  max-width: 780px;
  margin: 0 auto;
}
h1 {
  font-size: 22pt;
  font-weight: 700;
  color: #1A1A1A;
  margin-top: 0;
  margin-bottom: 8pt;
  border-bottom: 2px solid #E8EAED;
  padding-bottom: 6pt;
}
h2 {
  font-size: 16pt;
  font-weight: 700;
  color: #1A73E8;
  margin-top: 20pt;
  margin-bottom: 6pt;
}
h3 {
  font-size: 13pt;
  font-weight: 700;
  color: #3C4043;
  margin-top: 14pt;
  margin-bottom: 4pt;
}
p {
  margin-top: 0;
  margin-bottom: 8pt;
}
ul, ol {
  margin-top: 2pt;
  margin-bottom: 10pt;
  padding-left: 20pt;
}
li {
  margin-bottom: 4pt;
}
a {
  color: #1155CC;
  text-decoration: underline;
}
hr {
  border: none;
  border-top: 1px solid #DADCE0;
  margin: 16pt 0;
}
table {
  border-collapse: collapse;
  width: 100%;
  margin: 12pt 0;
  font-size: 10.5pt;
}
th {
  background-color: #F1F3F4;
  color: #202124;
  font-weight: 700;
  text-align: left;
  padding: 8pt 10pt;
  border: 1px solid #DADCE0;
}
td {
  padding: 7pt 10pt;
  border: 1px solid #DADCE0;
  vertical-align: top;
}
code {
  font-family: "Roboto Mono", Menlo, Consolas, monospace;
  font-size: 9.5pt;
  background-color: #F1F3F4;
  padding: 1pt 4pt;
  border-radius: 3px;
}
pre {
  font-family: "Roboto Mono", Menlo, Consolas, monospace;
  font-size: 9.5pt;
  background-color: #F8F9FA;
  border: 1px solid #DADCE0;
  padding: 10pt 12pt;
  margin: 10pt 0;
  white-space: pre-wrap;
}
pre code {
  background-color: transparent;
  padding: 0;
}
blockquote {
  border-left: 3pt solid #DADCE0;
  margin: 10pt 0;
  padding: 4pt 12pt;
  color: #5F6368;
}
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


def build_styled_html(md_path: Path, title: str | None = None) -> str:
    """Return a full standalone HTML document styled for Google Docs import/paste."""
    md_text = md_path.read_text(encoding="utf-8")
    doc_title = title or md_path.stem.replace("-", " ").replace("_", " ").title()
    body = _md_to_html_fragment(md_text)
    return (
        "<!DOCTYPE html>\n"
        "<html lang=\"en\">\n"
        "<head>\n"
        "<meta charset=\"utf-8\">\n"
        f"<title>{html.escape(doc_title)}</title>\n"
        f"<style>{CSS}</style>\n"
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
    html_doc = build_styled_html(args.input, title=args.title)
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
