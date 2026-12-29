---
name: sos-pwa-validation
description: "Verify SimeonOnSecurity service worker registration, PWA manifest and scope, cached revisits, offline navigation, and worker upgrades. Use when changing or diagnosing offline behavior, prefetching, or stale PWA content."
---

# Verify the progressive web app

Read [rule 27](../../../.clinerules/27-web-quality-and-lighthouse.md) for browser evidence. Use [Hugo validation](../sos-hugo-validation/SKILL.md) for the applicable build. Start with the [registration partial](../../../layouts/partials/load_service_worker.html), [worker](../../../static/service-worker.js), [prefetch helper](../../../static/js/sw-prefetch.js), [manifest](../../../static/manifest.json) and [offline fallback](../../../static/offline.html).

1. Choose affected origin and locale. Open the rendered site over HTTPS or loopback in an isolated browser profile. Check manifest link, resolved start URL and scope, and affected icons.
2. In the service-worker panel, confirm the expected script registers, activates and controls an in-scope page. Record worker state and any registration or manifest errors.
3. Visit a representative page twice. Inspect cache and network sources. Go offline in the test profile. Verify visited content separately from fallback on another URL absent from all Cache Storage, including prefetch.
4. Return online and confirm an uncached page loads normally. Test slow connections if the change affects the worker's slow-connection branch.
5. For updates, install the previous worker, then serve the candidate on the same isolated origin. Record controlling workers before and after, replaced caches and whether the update notice works when affected. Verify the candidate serves the expected page or asset revision after update.
6. For stale content, compare normal and worker-bypassed responses in the test profile with the requested build artifact. Inspect HTTP cache headers and Cache Storage separately. Use [release validation](../sos-release-validation/SKILL.md) for missing or stale deployment evidence.
