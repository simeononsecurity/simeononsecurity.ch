# Client-Side Tools: Privacy, Recalculation, and Verification

Pair front-matter-only `content/<slug>/_index.en.md` (`layout: "<slug>"`) with
`layouts/section/<slug>.html`. List tools in `content/tools/index.en.md`.

Use [sos-build-browser-tool](../.agents/skills/sos-build-browser-tool/SKILL.md)
to create or fix utilities and
[sos-third-party-integrations](../.agents/skills/sos-third-party-integrations/SKILL.md)
to check analytics activation or network requests. Enforce both rules below.

## Rule 1: Every Tool Runs 100% Client-Side

Honor the tools index data-handling table. Never transmit user input. For local tools,
ban `fetch`, `XMLHttpRequest`, remote `src` and form posts. When local processing
is impossible, name the exception on the tool page. Two exist.

| Tool | Exception | Why |
|------|-----------|-----|
| **What's My IP** | Queries `ipify.org` | The browser must ask someone for the address |
| **Security Headers Check** | Requests a user-supplied URL | The response depends on the remote host |

Always parse pasted input locally. Browsers hide the TLS handshake from JavaScript,
so live SSL certificate lookup would disclose the hostname to a third party.
Direct readers to run `openssl s_client -connect host:443 -showcerts` and paste
the chain.

Require zero matches for local layouts.

```bash
grep -cE 'fetch\(|XMLHttpRequest|src="http' layouts/section/<slug>.html
```

## Rule 2: Derived Values Must Recalculate on Modification

Recompute checksums, hashes, fingerprints, error-detection values and all other
integrity results whenever any contributing input changes. Never rely on a button
alone or show stale digests beside edited data. Cover ECC, ERC, CRC, LRC, parity,
Luhn, cryptographic hashes, HMAC, key fingerprints, certificate signatures and
time-based codes.

Debounce every contributing input. Clear outputs on empty input to avoid
mid-typing errors.

```js
(function () {
  var timer = null;
  function auto() {
    if (timer) { clearTimeout(timer); }
    timer = setTimeout(function () {
      var el = document.getElementById('<inputId>');
      if (!el) { return; }
      if (!el.value.trim()) { <clearFn>(); return; }
      <computeFn>(false);
    }, 250);
  }
  ['<inputId>'].forEach(function (id) {
    var el = document.getElementById(id);
    if (el) { el.addEventListener('input', auto); el.addEventListener('change', auto); }
  });
})();
```

### Analytics Fires Only on Explicit Activation

Gate the event with a `track` parameter on the compute function.

```js
if (track !== false) { yieldToMain(sendTrackingEvent); }
```

Call without arguments on button clicks. Pass `false` on every automatic path.
When adding one, audit all callers, especially background `setInterval` and
initial load. Without the gate, listeners risk tracking every keystroke and
TOTP sends a gtag `conversion` every 30 seconds while the tab stays open.

### The Integrity Tool Inventory

| Tool | Derived value | Status |
|------|---------------|--------|
| `magnetic-stripe-decoder` | LRC, odd parity, Luhn | Auto |
| `hash-calculator` (+ theme `hash_calculator`) | MD5, SHA-1/256/512, RIPEMD-160 | Auto |
| `hmac-calculator` | HMAC signature, hex and Base64 | Auto |
| `totp-generator` | TOTP, HOTP | Auto, plus a 30 second interval |
| `password-checker` | Brute-force time estimate | Auto |
| `ssh-key-fingerprint` | SHA-256 key fingerprint | Auto |
| `ssl-certificate-info` | Fingerprints, validity, key size | Auto |
| `ssl-chain-tester` | Signature verification per link | Auto |

Add every new integrity tool to this list.

## Verifying a Tool Before Committing

Use [rule 27](27-web-quality-and-lighthouse.md) for browser audits,
[rule 25](25-web-accessibility.md) for user flows and
[rule 26](26-webmcp.md) for exposed WebMCP interfaces.

Supplement layout unit tests by extracting and running shipped JavaScript.

**1. Check syntax.** Strip Hugo templates inside `<script>` before `node --check`.

```python
import re, subprocess, tempfile, os
html = open('layouts/section/<slug>.html', encoding='utf-8').read()
js = '\n'.join(re.findall(r'<script>(.*?)</script>', html, re.S)).replace('{{','').replace('}}','')
t = tempfile.NamedTemporaryFile('w', suffix='.js', delete=False); t.write(js); t.close()
print(subprocess.run(['node','--check',t.name], capture_output=True, text=True).returncode)
```

**2. Compare real artifacts with independent references.** Never use your own
output as expected results. Prior checks used `openssl` for certificates,
`ssh-keygen -lf` for key fingerprints, Node's `crypto` for hashes and HMAC,
RFC 6238 vectors for TOTP and ISO/IEC 7811-2 tables for stripe encoding.

**3. Test recalculation through a DOM stub.** Have `getElementById` return
cached elements with registered listeners. Dispatch `input`, wait past debounce
and read the output element. Count `gtag` calls in the same run. Expect zero
automatic events.

```js
el.addEventListener = (t, f) => { (el._h[t] = el._h[t] || []).push(f); };
el.dispatch = t => { (el._h[t] || []).forEach(f => f({ target: el })); };
```

Supply `window.crypto` via `global.window.crypto = require('crypto').webcrypto`.
HMAC and TOTP correctly stop without `window.crypto.subtle`, causing false
failures in incomplete stubs.

**4. Check the reference before editing.** Past harness errors included a
duplicate expected sentinel, mistyped CVSS tuple and nonexistent pattern name.
Two failures were genuine tool defects. Identify which side failed first.

## Reference: ISO/IEC 7811-2 Stripe Character Encoding

Keep track mappings separate. Readers reject the LRC from a shared mapping.

| Track | Format | Code derivation | Start sentinel | Field separator | End sentinel |
|-------|--------|-----------------|----------------|-----------------|--------------|
| **1** | ALPHA, 6 data bits + odd parity | ASCII minus `0x20` | `%` = `0x05` | `^` = `0x3E` | `?` = `0x1F` |
| **2** | BCD, 4 data bits + odd parity | low nibble of ASCII | `;` = `0x0B` | `=` = `0x0D` | `?` = `0x0F` |

Track 1 maps `'A'` to `0x21`, `'0'` to `0x10` and space to `0x00`.
Track 2 maps `'0'` to `0x00` and `'9'` to `0x09`.

Emit the LRC as a printable character. XOR every character's data bits from
start through end sentinel inclusive, then apply the track offset.

```js
String.fromCharCode((xorOfDataValues & mask) + offset)   // offset 0x20 track 1, 0x30 track 2
```

Report stripe parity separately. Including parity in the emitted ASCII string
produces a control character on track 2 and a wrong letter on track 1.

Never ship real card data. Use test PAN `4111111111111111` and synthetic expiry,
service code and discretionary digits. Replacing only the PAN leaves real values
in the repo. Scan for fragments as well as full numbers.

## Layout Conventions for a New Tool

Copy an existing layout. Preserve these shared elements.

- `{{ define "main" }}`, `utility-frame.html` and a `main.utility-frame` wrapper.
  Let inner panels use the frame width.
- `style-append.css` preload, breadcrumbs and shared ad partial.
- `<style scoped>` with a unique class prefix. Browsers treat these rules as
  global. Check collisions with `grep -c '<prefix>-' layouts/section/<other>.html`.
- A plain-language note explaining in-browser processing.
- `yieldToMain` and a `gtag` call inside `try/catch` for tracking.

Fix both hyphen and underscore copies under `layouts/section/`, such as
`hash-calculator`/`hash_calculator` and `password-checker`/`password_checker`.
Project files override theme copies. A single-copy fix silently disappears
when the other resolves.

Add the tool to `content/tools/index.en.md`. Apply Rule 2 for integrity values.

## NAS Capacity Planner

`layouts/section/nas-capacity-planner.html` serves localized `/nas-capacity-planner/`
sections. Keep labels, help and errors in all 17 `i18n/` locale files. Link
translated comparisons to the same root-relative route to preserve locale hosts.

- Model one active group of equal-size disks. Mirrors hold one disk's capacity.
  RAIDZ1 and dedicated single-parity arrays subtract one disk's capacity.
  RAIDZ2 subtracts two disks' capacity.
  Display layout minimums. Some products require more disks.
- Apply reserve percentage to estimated usable capacity before rounding.
  Derive TB and TiB from the same unrounded value.
- Test all four layouts, empty and invalid inputs, 0% and 100% reserves.
  Confirm recalculation on edits and zero tool analytics events.

## Verify utility layout widths

`layouts/partials/utility-frame.html` sets an 800px maximum width, 1rem side
gutters and frame limits for controls and ad placeholders. Keep tool-specific
control and result styles. Wrap or scroll wide results inside their area.
Avoid document-level horizontal scrolling.

Render with English alternate config. With Playwright and its Chromium installed,
run `python3 tools/check_utility_layouts.py <rendered-output>`. The checker
follows Tools catalog and practice quiz routes at 320, 390, 768 and 1440 CSS
pixels. Exercise populated tables and long results when changing them.

## When a Full Build Is Needed

For isolated tool layouts, use unit tests, extracted JavaScript checks, DOM
recalculation tests and a targeted render. Skip routine full builds.

Run a full EN build for shared layouts, theme overrides, shared CSS or JavaScript,
Hugo configuration, output formats, shortcodes, resource processing or other
widely shared components. Roughly 34,000 pages take 10 to 15 minutes, exceeding
the 30 second command timeout. Launch in the background and poll.

```bash
nohup npx hugo --minify -D --config config/language/en/config.toml --destination /tmp/en_tools > /tmp/en_tools.log 2>&1 &
grep -o 'Total in [0-9]* ms' /tmp/en_tools.log
```

Count rendered pages. Never gauge progress by top-level directories. Their
count stays flat while thousands of files appear under `articles/`, `guides/`
and similar directories. This once led to stopping a healthy build.

```bash
find /tmp/en_tools -name index.html | wc -l
```
