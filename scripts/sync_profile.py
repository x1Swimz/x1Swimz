#!/usr/bin/env python3
"""Sync x1Swimz GitHub profile SVGs and README Recent Releases from GitHub API."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

OWNER = "x1Swimz"
FLAGSHIP_REPO = "x1t-hub"
API_BASE = "https://api.github.com"
SVG_NS = "{http://www.w3.org/2000/svg}"
MAX_RELEASE_ITEMS = 3
RELEASES_START = "<!-- RELEASES:START -->"
RELEASES_END = "<!-- RELEASES:END -->"

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"
SVG_TARGETS: dict[Path, list[str]] = {
    REPO_ROOT / "assets" / "hero-dark.svg": ["latest_version", "total_stars"],
    REPO_ROOT / "assets" / "hero-light.svg": ["latest_version", "total_stars"],
    REPO_ROOT / "assets" / "card-x1t-dark.svg": ["hub_version"],
    REPO_ROOT / "assets" / "card-x1t-light.svg": ["hub_version"],
}


class GitHubApiError(RuntimeError):
    """Raised when a GitHub API request fails or returns unexpected data."""


def _build_headers() -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{OWNER}-profile-sync/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_json(url: str) -> tuple[Any, dict[str, str]]:
    """Fetch JSON from GitHub API with rate-limit awareness and one 5xx retry."""
    headers = _build_headers()
    last_error: GitHubApiError | None = None

    for attempt in range(2):
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                raw = resp.read().decode("utf-8")
                resp_headers = {k.lower(): v for k, v in resp.headers.items()}
                try:
                    return json.loads(raw), resp_headers
                except json.JSONDecodeError as exc:
                    raise GitHubApiError(f"Invalid JSON from {url}: {exc}") from exc
        except urllib.error.HTTPError as exc:
            remaining = exc.headers.get("X-RateLimit-Remaining")
            retry_after = exc.headers.get("Retry-After")
            detail = f"HTTP {exc.code} {exc.reason} for {url}"
            if remaining == "0":
                detail += f" (rate limit exhausted; retry_after={retry_after or 'unknown'})"
                raise GitHubApiError(detail) from exc
            last_error = GitHubApiError(detail)
            if 500 <= exc.code < 600 and attempt == 0:
                delay = 2.0
                if retry_after and retry_after.isdigit():
                    delay = min(float(retry_after), 5.0)
                time.sleep(delay)
                continue
            raise last_error from exc
        except urllib.error.URLError as exc:
            raise GitHubApiError(f"Network error for {url}: {exc.reason}") from exc

    assert last_error is not None
    raise last_error


def fetch_latest_tag() -> str:
    data, _ = fetch_json(f"{API_BASE}/repos/{OWNER}/{FLAGSHIP_REPO}/releases/latest")
    if not isinstance(data, dict) or not data.get("tag_name"):
        raise GitHubApiError("Latest release response missing tag_name.")
    return str(data["tag_name"]).strip()


def fetch_recent_releases(limit: int = MAX_RELEASE_ITEMS) -> list[dict[str, str]]:
    data, _ = fetch_json(f"{API_BASE}/repos/{OWNER}/{FLAGSHIP_REPO}/releases?per_page=10")
    if not isinstance(data, list):
        raise GitHubApiError("Releases response is not a list.")

    items: list[dict[str, str]] = []
    for entry in data:
        if not isinstance(entry, dict) or entry.get("draft"):
            continue
        tag = str(entry.get("tag_name") or "").strip()
        url = str(entry.get("html_url") or "").strip()
        if not tag or not url:
            continue
        title = str(entry.get("name") or tag).strip()
        published_raw = str(entry.get("published_at") or entry.get("created_at") or "").strip()
        pub_date = published_raw[:10] if len(published_raw) >= 10 else "unknown"
        items.append({"tag": tag, "title": title, "url": url, "date": pub_date})
        if len(items) >= limit:
            break

    if not items:
        raise GitHubApiError("No published releases found.")
    return items


def fetch_total_stars() -> int:
    total = 0
    for page in range(1, 21):
        data, headers = fetch_json(
            f"{API_BASE}/users/{OWNER}/repos?type=owner&per_page=100&page={page}"
        )
        if not isinstance(data, list):
            raise GitHubApiError("Repositories response is not a list.")
        for repo in data:
            if isinstance(repo, dict):
                stars = repo.get("stargazers_count", 0)
                if isinstance(stars, int):
                    total += stars
        if headers.get("x-ratelimit-remaining") == "0":
            break
        if len(data) < 100:
            break
    return total


def format_releases_block(releases: list[dict[str, str]]) -> str:
    lines = [
        f"- [`{rel['tag']}`]({rel['url']}) — {rel['title']} (`{rel['date']}`)"
        for rel in releases
    ]
    return "\n".join(lines)


def replace_tspan_text(svg_text: str, tspan_id: str, new_value: str) -> str:
    """Update a single SVG <tspan id='...'> text value while preserving formatting."""
    ET.fromstring(svg_text)
    escaped = xml_escape(new_value)
    pattern = re.compile(
        rf'(<tspan\b[^>]*\bid="{re.escape(tspan_id)}"[^>]*>)(.*?)(</tspan>)',
        flags=re.DOTALL,
    )
    updated, count = pattern.subn(lambda m: f"{m.group(1)}{escaped}{m.group(3)}", svg_text)
    if count != 1:
        raise ValueError(f"Expected 1 <tspan id='{tspan_id}'> element, found {count}.")

    root = ET.fromstring(updated)
    matched = [
        el.text or ""
        for el in root.iter(f"{SVG_NS}tspan")
        if el.attrib.get("id") == tspan_id
    ]
    if matched != [new_value]:
        raise ValueError(
            f"Verification mismatch for <tspan id='{tspan_id}'>: {matched!r} != [{new_value!r}]"
        )
    return updated


def replace_releases_block(readme_text: str, new_block: str) -> str:
    pattern = re.compile(
        rf"({re.escape(RELEASES_START)}\n)(.*?)(\n{re.escape(RELEASES_END)})",
        flags=re.DOTALL,
    )
    updated, count = pattern.subn(lambda m: f"{m.group(1)}{new_block}{m.group(3)}", readme_text)
    if count != 1:
        raise ValueError(f"Expected 1 RELEASES marker block in README.md, found {count}.")
    return updated


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Sync x1Swimz GitHub profile assets and README.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Fetch live metadata and report planned edits without modifying files.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    auth_mode = "GITHUB_TOKEN" if os.getenv("GITHUB_TOKEN", "").strip() else "unauthenticated"
    print(f"Sync mode: {'dry-run' if args.dry_run else 'write'} | auth={auth_mode}")

    try:
        latest_version = fetch_latest_tag()
        releases = fetch_recent_releases()
        total_stars = str(fetch_total_stars())
    except GitHubApiError as exc:
        print(f"[ERROR] GitHub API sync aborted (seeded files untouched): {exc}", file=sys.stderr)
        return 1

    values = {
        "latest_version": latest_version,
        "hub_version": latest_version,
        "total_stars": total_stars,
    }
    print(f"Fetched: latest_version={latest_version}, total_stars={total_stars}, releases={len(releases)}")

    pending_writes: list[tuple[Path, str]] = []

    for svg_path, tspan_ids in SVG_TARGETS.items():
        if not svg_path.is_file():
            print(f"[ERROR] Missing SVG target: {svg_path}", file=sys.stderr)
            return 1
        original = svg_path.read_text(encoding="utf-8")
        updated = original
        try:
            for tspan_id in tspan_ids:
                updated = replace_tspan_text(updated, tspan_id, values[tspan_id])
        except (ET.ParseError, ValueError) as exc:
            print(f"[ERROR] {svg_path.relative_to(REPO_ROOT)}: {exc}", file=sys.stderr)
            return 1

        rel_name = svg_path.relative_to(REPO_ROOT).as_posix()
        if updated == original:
            print(f"UNCHANGED {rel_name}")
        else:
            verb = "WOULD UPDATE" if args.dry_run else "UPDATED"
            print(f"{verb} {rel_name} ({', '.join(f'{k}={values[k]}' for k in tspan_ids)})")
            pending_writes.append((svg_path, updated))

    if not README_PATH.is_file():
        print(f"[ERROR] Missing README target: {README_PATH}", file=sys.stderr)
        return 1

    readme_orig = README_PATH.read_text(encoding="utf-8")
    releases_block = format_releases_block(releases)
    try:
        readme_updated = replace_releases_block(readme_orig, releases_block)
    except ValueError as exc:
        print(f"[ERROR] README.md: {exc}", file=sys.stderr)
        return 1

    if readme_updated == readme_orig:
        print("UNCHANGED README.md")
    else:
        verb = "WOULD UPDATE" if args.dry_run else "UPDATED"
        print(f"{verb} README.md (RELEASES block)")
        pending_writes.append((README_PATH, readme_updated))

    if not args.dry_run:
        for path, content in pending_writes:
            path.write_text(content, encoding="utf-8", newline="\n")

    print(f"Summary: {len(pending_writes)} file(s) {'planned' if args.dry_run else 'written'}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
