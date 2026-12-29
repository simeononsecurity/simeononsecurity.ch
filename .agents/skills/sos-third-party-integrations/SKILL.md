---
name: sos-third-party-integrations
description: "Review SimeonOnSecurity third-party scripts, analytics, ads, embeds, and hosting proxies. Use to verify request timing, data sent, browser security policy, and visitor-facing disclosures."
---

# Verify third-party integrations

Read [rule 09](../../../.clinerules/09-hugo-shortcodes-and-partials.md) for embed defaults, [rule 16](../../../.clinerules/16-client-side-tools.md) for tool input and analytics and [rule 27](../../../.clinerules/27-web-quality-and-lighthouse.md) for browser evidence.

1. Trace the active template or shortcode to its script, iframe or handler. Identify expected triggers, browser URLs, upstream origins and data categories. Inspect [`static/_redirects`](../../../static/_redirects) for same-origin proxies. Check the page's disclosure or fallback. Use [ad partials](../sos-ad-partials/SKILL.md) for site-owned referral placement.
2. Choose the appropriate build mode. Some templates skip provider scripts when `hugo.IsServer` is true. Test the rendered route in an isolated browser with synthetic input. Keep sensitive payloads out of shared evidence.
3. Compare requests in the browser's network log at initial load and after the relevant action, such as an embed click or explicit tool activation.
   - Inspect initiators, destinations and data. Same-origin proxies sometimes forward data externally. Mark upstream handling unverified if only the browser request is visible.
   - Check available consent and disabled states. Where rule 16 requires local processing, verify automatic changes send no tool input and fire no activation event. Test the supported fallback for blocked or unavailable providers.
4. Keep CSP restrictions in place. Compare effective hosted response headers and browser console with [`netlify.toml`](../../../netlify.toml) and [`static/_headers`](../../../static/_headers). Check the applicable directive and script or iframe attributes. Use [release validation](../sos-release-validation/SKILL.md) for deployed evidence.
5. Report route, build mode, observed timing and destinations, blocked requests, disclosure gaps and any unverified hosting behavior.
