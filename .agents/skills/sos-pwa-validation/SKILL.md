---
name: sos-pwa-validation
description: "Verify SimeonOnSecurity service worker registration, PWA manifest and scope, cached revisits, offline navigation, and worker upgrades. Use when changing or diagnosing offline behavior, prefetching, or stale PWA content."
---

# Verify the progressive web app

Read [rule 27](../../../.clinerules/27-web-quality-and-lighthouse.md) for browser evidence and use [Hugo validation](../sos-hugo-validation/SKILL.md) for the applicable build. Start with the [registration partial](../../../layouts/partials/load_service_worker.html), [worker](../../../static/service-worker.js), [prefetch helper](../../../static/js/sw-prefetch.js), [manifest](../../../static/manifest.json), and [offline fallback](../../../static/offline.html).

1. Choose the affected origin and locale. In an isolated browser profile, open the rendered site on HTTPS or a loopback origin. Inspect the manifest link, resolved start URL and scope, and affected icons. Use the browser's service-worker panel to confirm the expected script registers, activates, and controls a page within scope. Record the observed worker state and any registration or manifest error.
2. Visit a representative page, repeat the navigation, and inspect cache and network sources. Go offline in the test profile. Check the visited page and a separate URL absent from Cache Storage, including the prefetch cache. Verify the visited content and the fallback separately. Return online and verify an uncached page loads normally. Check slow-connection behavior when the change affects that branch of the worker.
3. For an update, install the previous worker on the same isolated origin, then serve the candidate there. Record which worker controls the page before and after the update, which caches are replaced, and whether the update notice works when affected. Verify the candidate serves the expected page or asset revision after the update.
4. For stale content, compare the ordinary browser response, a response bypassing the worker in the test profile, and the requested build's artifact. Inspect HTTP cache headers and Cache Storage separately. Use [release validation](../sos-release-validation/SKILL.md) for missing or stale deployment evidence.
