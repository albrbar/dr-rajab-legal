#!/usr/bin/env python3
"""One-way, allow-listed DRAB document backup from GitHub Actions.

Only the configured Markdown roadmap is uploaded. No deletes, moves, recursive
sync, patient data, or arbitrary paths are supported.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from urllib.parse import quote

import requests

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/DRAB/DRAB-Digital-Ecosystem-and-Skills-Roadmap.md"
FILENAME = SOURCE.name
TIMEOUT = 45


def request(method: str, url: str, **kwargs):
    response = requests.request(method, url, timeout=TIMEOUT, **kwargs)
    if not response.ok:
        raise RuntimeError(f"{method} {url} failed: HTTP {response.status_code}: {response.text[:500]}")
    return response


def sync_box(content: bytes) -> str:
    token = os.environ["BOX_ACCESS_TOKEN"]
    folder_id = os.environ.get("BOX_FOLDER_ID", "445254028389")
    headers = {"Authorization": f"Bearer {token}"}
    items = request(
        "GET",
        f"https://api.box.com/2.0/folders/{folder_id}/items",
        headers=headers,
        params={"limit": 100, "fields": "id,name,type"},
    ).json().get("entries", [])
    existing = next((item for item in items if item.get("type") == "file" and item.get("name") == FILENAME), None)
    attributes = {"name": FILENAME, "parent": {"id": folder_id}}
    files = {"file": (FILENAME, content, "text/markdown; charset=utf-8")}
    if existing:
        response = request(
            "POST",
            f"https://upload.box.com/api/2.0/files/{existing['id']}/content",
            headers=headers,
            data={"attributes": json.dumps(attributes)},
            files=files,
        )
        return f"Box: updated version of {FILENAME} (file {existing['id']})"
    response = request(
        "POST",
        "https://upload.box.com/api/2.0/files/content",
        headers=headers,
        data={"attributes": json.dumps(attributes)},
        files=files,
    )
    entry = response.json()["entries"][0]
    return f"Box: uploaded {FILENAME} (file {entry['id']})"


def sync_dropbox(content: bytes) -> str:
    token = os.environ["DROPBOX_ACCESS_TOKEN"]
    folder = os.environ["DROPBOX_FOLDER_PATH"].rstrip("/")
    path = f"{folder}/{FILENAME}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Dropbox-API-Arg": json.dumps({"path": path, "mode": "overwrite", "autorename": False, "mute": True}),
        "Content-Type": "application/octet-stream",
    }
    result = request("POST", "https://content.dropboxapi.com/2/files/upload", headers=headers, data=content).json()
    return f"Dropbox: saved {result.get('path_display', path)}"


def sync_onedrive(content: bytes) -> str:
    token = os.environ["ONEDRIVE_ACCESS_TOKEN"]
    folder = os.environ["ONEDRIVE_FOLDER_PATH"].strip("/")
    remote_path = f"{folder}/{FILENAME}"
    encoded_path = quote(remote_path, safe="/")
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "text/markdown"}
    result = request(
        "PUT",
        f"https://graph.microsoft.com/v1.0/me/drive/root:/{encoded_path}:/content",
        headers=headers,
        data=content,
    ).json()
    return f"OneDrive: saved {result.get('name', FILENAME)} (item {result.get('id', 'unknown')})"


def main() -> int:
    if not SOURCE.is_file():
        print(f"ERROR: allow-listed source is missing: {SOURCE}", file=sys.stderr)
        return 2

    content = SOURCE.read_bytes()
    if not content.strip():
        print("ERROR: source file is empty; refusing to sync.", file=sys.stderr)
        return 2

    targets = [
        ("Box", "BOX_ACCESS_TOKEN", sync_box),
        ("Dropbox", "DROPBOX_ACCESS_TOKEN", sync_dropbox),
        ("OneDrive", "ONEDRIVE_ACCESS_TOKEN", sync_onedrive),
    ]
    configured = 0
    failures = 0
    for name, secret, fn in targets:
        if not os.environ.get(secret):
            print(f"SKIP {name}: secret {secret} is not configured.")
            continue
        configured += 1
        try:
            print(fn(content))
        except Exception as exc:
            failures += 1
            print(f"ERROR {name}: {exc}", file=sys.stderr)

    if configured == 0:
        print("No cloud target is configured. Add at least one repository secret and rerun.", file=sys.stderr)
        return 3
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
