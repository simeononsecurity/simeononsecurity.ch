#!/usr/bin/env python3
"""Submit changed URLs from the public sitemaps to IndexNow."""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

KEY = "1d42bc877b72c863bbae24864c0ae7a0"
HOSTS = [
    "https://simeononsecurity.com",
    "https://ar.simeononsecurity.com",
    "https://bn.simeononsecurity.com",
    "https://ca.simeononsecurity.com",
    "https://de.simeononsecurity.com",
    "https://es.simeononsecurity.com",
    "https://fr.simeononsecurity.com",
    "https://hi.simeononsecurity.com",
    "https://it.simeononsecurity.com",
    "https://ja.simeononsecurity.com",
    "https://nl.simeononsecurity.com",
    "https://pa.simeononsecurity.com",
    "https://pl.simeononsecurity.com",
    "https://pt.simeononsecurity.com",
    "https://ro.simeononsecurity.com",
    "https://ru.simeononsecurity.com",
    "https://zh.simeononsecurity.com",
]
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
USER_AGENT = "simeononsecurity-indexnow/1.0"


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def parse_sitemap(data: bytes) -> tuple[list[str], list[tuple[str, str]]]:
    root = ET.fromstring(data)
    if root.tag == NS + "sitemapindex":
        return [loc.text.strip() for loc in root.iter(NS + "loc") if loc.text], []
    urls = []
    for item in root.iter(NS + "url"):
        loc = item.find(NS + "loc")
        lastmod = item.find(NS + "lastmod")
        if loc is not None and loc.text:
            urls.append((loc.text.strip(), lastmod.text.strip() if lastmod is not None and lastmod.text else ""))
    return [], urls


def parse_date(value: str) -> datetime | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def collect(host: str, days: int) -> list[str]:
    pending = [host + "/sitemap.xml"]
    seen: set[str] = set()
    urls: dict[str, str] = {}
    while pending:
        sitemap = pending.pop(0)
        if sitemap in seen:
            continue
        seen.add(sitemap)
        try:
            data = fetch(sitemap)
        except Exception as exc:
            print(f"{host} sitemap fetch failed {sitemap} {exc}", file=sys.stderr)
            continue
        children, items = parse_sitemap(data)
        pending.extend(children)
        for loc, lastmod in items:
            urls[loc] = lastmod
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    changed = []
    for loc, lastmod in urls.items():
        modified = parse_date(lastmod)
        if loc.rstrip("/") == host or (modified is not None and modified >= cutoff):
            changed.append(loc)
    return sorted(set(changed))


def submit(host: str, urls: list[str], dry_run: bool) -> None:
    if not urls:
        print(f"{host} no changed URLs")
        return
    for offset in range(0, len(urls), 10000):
        batch = urls[offset:offset + 10000]
        if dry_run:
            print(f"{host} dry-run {len(batch)} URLs")
            continue
        payload = {
            "host": host.split("://", 1)[1],
            "key": KEY,
            "urlList": batch,
        }
        request = urllib.request.Request(
            "https://api.indexnow.org/indexnow",
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                print(f"{host} submitted {len(batch)} status {response.status}")
        except urllib.error.HTTPError as exc:
            print(f"{host} submit failed {exc.code} {exc.read()[:200]!r}", file=sys.stderr)
        except Exception as exc:
            print(f"{host} submit failed {exc}", file=sys.stderr)


def main() -> int:
    parser = argparse.ArgumentParser(description="Submit changed sitemap URLs to IndexNow.")
    parser.add_argument("--days", type=int, default=7, help="Include URLs with lastmod in this many days")
    parser.add_argument("--dry-run", action="store_true", help="Print counts without submitting")
    parser.add_argument("--host", action="append", help="Limit to one host (repeatable)")
    args = parser.parse_args()
    hosts = args.host or HOSTS
    for host in hosts:
        submit(host, collect(host, args.days), args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
