---
name: sos-third-party-integrations
description: "Review SimeonOnSecurity third-party scripts, analytics, ads, embeds, and hosting proxies. Use to verify request timing, data sent, browser security policy, and visitor-facing disclosures."
---

# Verify third-party integrations

Read [rule 09](../../../.clinerules/09-hugo-shortcodes-and-partials.md) for embed defaults, [rule 16](../../../.clinerules/16-client-side-tools.md) for tool input and analytics behavior, and [rule 27](../../../.clinerules/27-web-quality-and-lighthouse.md) for browser evidence.

1. Trace the integration from the active template or shortcode to its script, iframe, or event handler. Identify each expected trigger, browser URL, upstream origin, and category of data sent. Inspect [`static/_redirects`](../../../static/_redirects) for same-origin proxy paths and check the page's actual disclosure or fallback. Use [ad partials](../sos-ad-partials/SKILL.md) for site-owned referral placement.
2. Check the rendered route under the appropriate build mode. Some templates skip provider scripts when `hugo.IsServer` is true. In an isolated browser session, compare requests at initial load with requests after the relevant action, such as an embed click or explicit tool activation. Check applicable consent or disabled states where the integration exposes them. Use synthetic input and exclude sensitive payloads from shared evidence.
3. Inspect the initiator, destinations, and data in the browser's network log. A same-origin request may forward data to an outside provider. Mark upstream handling unverified when only the browser-facing request is observable. Where rule 16 requires local processing, check that automatic input changes send no tool input and fire no activation event. Verify the supported fallback if a provider is blocked or unavailable.
4. Compare the effective hosted response headers and browser console with [`netlify.toml`](../../../netlify.toml) and [`static/_headers`](../../../static/_headers). Check the applicable CSP directive and script or iframe attributes. Keep CSP restrictions in place during validation. Report the route, build mode, observed timing and destinations, blocked requests, disclosure gaps, and any unverified hosting behavior. Use [release validation](../sos-release-validation/SKILL.md) for deployed evidence.
