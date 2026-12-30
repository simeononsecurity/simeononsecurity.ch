import assert from "node:assert/strict";
import { test } from "node:test";

import newsSitemap, { removeExpiredNews } from "../netlify/edge-functions/news-sitemap.ts";

const hour = 60 * 60 * 1000;

function entry(name, timestamp) {
  return "<url><loc>https://example.test/" + name + "</loc>" +
    "<news:news><news:publication_date>" + timestamp +
    "</news:publication_date></news:news></url>";
}

function document(entries) {
  return '<?xml version="1.0" encoding="UTF-8"?>' +
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" ' +
    'xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">' +
    entries.join("\n") + "</urlset>";
}

test("filters entries by their original publication timestamp", () => {
  const now = Date.parse("2026-12-30T00:00:00Z");
  const valid = entry("recent", new Date(now - 48 * hour + 1).toISOString());
  const current = entry("current", new Date(now).toISOString());

  const xml = document([
    entry("at-cutoff", new Date(now - 48 * hour).toISOString()),
    valid,
    entry("future", new Date(now + 1).toISOString()),
    current,
    entry("invalid", "unknown"),
  ]);

  const filtered = removeExpiredNews(xml, now);
  assert.match(filtered, /example\.test\/recent/);
  assert.match(filtered, /example\.test\/current/);
  assert.doesNotMatch(filtered, /at-cutoff|future|invalid/);
  assert.match(removeExpiredNews(document([valid]), now + 48 * hour), /<urlset .+><\/urlset>$/);
});

test("serves fresh XML from an older artifact without its cache validators", async () => {
  const stale = entry("stale", new Date(Date.now() - 72 * hour).toISOString());
  const current = entry("current", new Date(Date.now()).toISOString());
  const request = new Request("https://example.test/news.xml", {
    headers: { "If-None-Match": '"static-artifact"' },
  });

  const response = await newsSitemap(request, {
    next: async () => new Response(document([stale, current]), {
      headers: {
        "Content-Encoding": "gzip",
        "Content-Length": "999",
        "ETag": '"static-artifact"',
        "Last-Modified": "Mon, 28 Dec 2026 10:00:00 GMT",
      },
    }),
  });

  assert.equal(response.status, 200);
  assert.equal(response.headers.get("content-type"), "application/xml; charset=utf-8");
  assert.equal(response.headers.get("cache-control"), "no-store");
  for (const header of ["content-encoding", "content-length", "etag", "last-modified"]) {
    assert.equal(response.headers.has(header), false);
  }
  const xml = await response.text();
  assert.match(xml, /example\.test\/current/);
  assert.doesNotMatch(xml, /example\.test\/stale/);
});

test("preserves redirects and leaves HEAD responses bodyless", async () => {
  const request = new Request("https://example.test/news.xml", { method: "HEAD" });
  const head = await newsSitemap(request, { next: async () => new Response(null) });
  assert.equal(await head.text(), "");
  assert.equal(head.headers.get("cache-control"), "no-store");

  const redirect = Response.redirect("https://other.example.test/news.xml", 301);
  const response = await newsSitemap(request, { next: async () => redirect });
  assert.equal(response, redirect);
});
