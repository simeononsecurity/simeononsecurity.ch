#!/usr/bin/env python3
"""Check the UTF-8 XML feeds and sitemaps before publishing a Hugo build."""

import argparse
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
OUTPUTS = {
    "index.xml": "rss",
    "fulltext.xml": "rss",
    "rssall.xml": "rss",
    "smartnews.xml": "rss",
    "sitemap.xml": SITEMAP_NS + "urlset",
    "imagessitemap.xml": SITEMAP_NS + "urlset",
    "news.xml": SITEMAP_NS + "urlset",
    "sitemap-index.xml": SITEMAP_NS + "sitemapindex",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("publish_dir", type=Path)
    args = parser.parse_args()
    failures = 0
    roots = {}

    for filename, expected_root in OUTPUTS.items():
        path = args.publish_dir / filename
        try:
            raw = path.read_bytes()
            raw.decode("utf-8")
            root = ElementTree.fromstring(raw)
            if root.tag != expected_root:
                raise ValueError(f"expected root {expected_root!r}, found {root.tag!r}")
            roots[filename] = root
        except (OSError, UnicodeError, ElementTree.ParseError, ValueError) as error:
            print(f"{path}: {error}")
            failures += 1

    if "sitemap.xml" in roots and "sitemap-index.xml" in roots:
        try:
            locations = roots["sitemap.xml"].findall(f"{SITEMAP_NS}url/{SITEMAP_NS}loc")
            origins = {urlsplit(location.text or "")[:2] for location in locations}
            if len(origins) != 1 or any(not scheme or not host for scheme, host in origins):
                raise ValueError("the regular sitemap must contain absolute URLs on one origin")
            children = roots["sitemap-index.xml"].findall(f"{SITEMAP_NS}sitemap/{SITEMAP_NS}loc")
            if not children:
                raise ValueError("the index is missing its child sitemaps")
            paths = set()
            for child in children:
                url = urlsplit(child.text or "")
                if url[:2] not in origins:
                    raise ValueError(f"child uses a different origin: {child.text!r}")
                if url.query or url.fragment or url.path not in {
                    "/sitemap.xml", "/imagessitemap.xml", "/news.xml",
                }:
                    raise ValueError(f"unexpected child URL: {child.text!r}")
                paths.add(url.path)
            if "/sitemap.xml" not in paths or len(paths) != len(children):
                raise ValueError("the index must include the regular sitemap and list each child once")
        except ValueError as error:
            print(f"{args.publish_dir / 'sitemap-index.xml'}: {error}")
            failures += 1

    print(f"Checked {len(OUTPUTS)} XML outputs, {failures} failed.")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
