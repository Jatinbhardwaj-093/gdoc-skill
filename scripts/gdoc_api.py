#!/usr/bin/env python3
"""Publish styled HTML or Markdown directly to Google Docs via Google Drive API."""

from __future__ import annotations

import argparse
import importlib.util
import sys
import tempfile
from pathlib import Path

CONFIG_DIR = Path.home() / ".config" / "gdoc"
CREDENTIALS_FILE = CONFIG_DIR / "credentials.json"
TOKEN_FILE = CONFIG_DIR / "token.json"
SCOPES = ["https://www.googleapis.com/auth/drive.file"]

REQUIRED_PACKAGES = ("googleapiclient", "google_auth_oauthlib", "google.auth")


def check_environment() -> tuple[bool, list[str]]:
    """Return whether API publishing is ready and a list of missing requirements."""
    missing: list[str] = []
    for pkg in REQUIRED_PACKAGES:
        try:
            spec = importlib.util.find_spec(pkg)
        except ModuleNotFoundError:
            spec = None
        if spec is None:
            missing.append(f"python package: {pkg}")
    if not CREDENTIALS_FILE.exists():
        missing.append(f"OAuth credentials file: {CREDENTIALS_FILE}")
    return (len(missing) == 0, missing)


def print_setup_help() -> None:
    print(
        """Google Docs API Setup:
1. Install Python dependencies in your active .venv:
   pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
2. In Google Cloud Console, enable the Google Drive API.
3. Create an OAuth 2.0 Client ID (Desktop app) and download JSON.
4. Save it to:
   ~/.config/gdoc/credentials.json
5. Re-run:
   python3 scripts/gdoc_api.py --check
"""
    )


def get_drive_service():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_FILE), SCOPES)
            creds = flow.run_local_server(port=0)
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")
    return build("drive", "v3", credentials=creds)


def publish_file(
    input_path: Path,
    title: str | None,
    theme: str = "blue",
    accent_color: str | None = None,
    font: str = "Arial",
    scale: str = "standard",
) -> str:
    from googleapiclient.http import MediaFileUpload

    doc_title = title or input_path.stem.replace("-", " ").replace("_", " ").title()
    html_path = input_path

    if input_path.suffix.lower() in {".md", ".markdown"}:
        from export_gdoc import build_styled_html

        styled = build_styled_html(
            input_path,
            title=doc_title,
            theme=theme,
            accent_color=accent_color,
            font=font,
            scale=scale,
        )
        tmp = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8")
        tmp.write(styled)
        tmp.close()
        html_path = Path(tmp.name)

    service = get_drive_service()
    metadata = {
        "name": doc_title,
        "mimeType": "application/vnd.google-apps.document",
    }
    media = MediaFileUpload(str(html_path), mimetype="text/html", resumable=True)
    created = service.files().create(body=metadata, media_body=media, fields="id,webViewLink").execute()
    doc_id = created["id"]
    return created.get("webViewLink") or f"https://docs.google.com/document/d/{doc_id}/edit"


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish formatted docs directly to Google Docs.")
    parser.add_argument("--check", action="store_true", help="Check if API credentials and packages are ready")
    parser.add_argument("--setup-help", action="store_true", help="Print Google Docs API setup instructions")
    sub = parser.add_subparsers(dest="command")

    pub = sub.add_parser("publish", help="Publish a Markdown or HTML file as a Google Doc")
    pub.add_argument("input", type=Path, help="Path to .md or .html file")
    pub.add_argument("--title", type=str, default=None, help="Google Doc title")
    pub.add_argument("--theme", default="blue", help="Color theme (blue, slate, emerald, warm, mono)")
    pub.add_argument("--accent-color", type=str, default=None, help="Custom hex accent color")
    pub.add_argument("--font", type=str, default="Arial", help="Primary font family")
    pub.add_argument("--scale", default="standard", help="Proportional size scale (compact, standard, editorial)")

    args = parser.parse_args()

    if args.setup_help:
        print_setup_help()
        return 0

    if args.check:
        ready, missing = check_environment()
        if ready:
            print("READY: Google Docs API publishing configured.")
            return 0
        print("NOT READY:")
        for item in missing:
            print(f"  - Missing {item}")
        return 1

    if args.command == "publish":
        ready, missing = check_environment()
        if not ready:
            print("Cannot publish via API. Missing:", file=sys.stderr)
            for item in missing:
                print(f"  - {item}", file=sys.stderr)
            print("Run with --setup-help or use export_gdoc.py for local/clipboard export.", file=sys.stderr)
            return 1
        if not args.input.exists():
            print(f"Error: File not found: {args.input}", file=sys.stderr)
            return 1
        url = publish_file(
            args.input,
            args.title,
            theme=args.theme,
            accent_color=args.accent_color,
            font=args.font,
            scale=args.scale,
        )
        print(f"Published Google Doc: {url}")
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
