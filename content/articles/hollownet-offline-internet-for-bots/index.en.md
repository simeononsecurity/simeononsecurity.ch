---
title: "Hollownet: An Offline Internet for Bot and Malware Labs"
date: 2026-12-07
lastmod: 2026-12-07
toc: true
draft: false
description: "Run Hollownet to give bots a self-contained HTTPS internet with DNS, per-site certificates, and a control panel."
genre: ["Network Security", "Malware Analysis", "Lab Automation"]
tags: ["Hollownet", "offline internet", "malware analysis lab", "bot testing", "cyber range", "DNS", "PKI", "Python"]
cover: "/img/cover/hollownet-offline-internet-for-bots.webp"
coverAlt: "Editorial illustration of a network appliance linked to a ring of website cards and a padlock."
coverCaption: ""
---

Malware sandboxes, bot detectors, and crawler test rigs need a web to browse. An isolated lab has no internet path by design. Point a client at a real site and the test fails or leaks traffic. **Hollownet** fills the gap with a self-contained internet in one Python process.

The [current release](https://github.com/simeononsecurity/Hollownet/releases) is **1.0.1**. The service answers DNS for every name, serves HTTPS with a certificate per site, generates realistic pages, and mirrors chosen real sites into offline packs. Every response from the service stays inside the lab. [Hollownet on GitHub](https://github.com/simeononsecurity/Hollownet)

*Run Hollownet only on an isolated lab network. The service answers for every domain and issues a trusted certificate for each one.*

## What Hollownet gives a lab

- **DNS for any name.** A built-in responder returns the service address for every query, or a stable per-site address from an address plan. The TTL is 300 seconds.
- **One certificate per site.** Each site gets its own key pair and certificate from a certificate authority unique to the deployment.
- **Generated sites.** The catalog holds 110 names: 70 real-world names and 40 invented ones. The renderer has thirteen layouts covering news, shops, search, video, social, reference, docs, corporate, forums, blogs, wikis, government, and education. Any name outside the catalog gets a stable category too.
- **Mirrored sites.** The crawler follows same-site links in a headless browser and saves static page snapshots with images, styles, fonts, and optional media.
- **Connectivity checks.** Windows NCSI, Chrome and Android, Firefox, Apple, and Ubuntu probes answer like the real endpoints. Lab clients report a normal connection and show no captive-portal popup.
- **Per-site latency.** A stable delay per host, optional jitter, and named profiles such as broadband, mobile, and satellite make flows differ on the wire.
- **Custom pages and payloads.** Operator files are served verbatim at a chosen URL, ahead of every other match.
- **A control panel.** A page at `hollownet.net` issues certificates, sets DNS records, and hosts payloads from inside the simulation.
- **A routed topology.** The generator builds FRR routers with eBGP from an address plan, so traffic crosses several hops and autonomous systems.
- **A self-audit.** The `audit` command crawls the service and fails on a dead end, a bad asset, or a certificate error.

{{< figure src="hollownet-site-types.gif" alt="Browser tour of generated Hollownet sites, including a wiki article, blog, government page, and shop" caption="Generated sites share a catalog and a renderer, and each site type gets its own layout" >}}

## Start it on one host

The service needs Python 3.10 or newer on Linux or macOS. The only runtime dependency is `cryptography`.

```bash
git clone https://github.com/simeononsecurity/Hollownet.git
cd Hollownet
python3 -m pip install .
hollownet pki init --state state
hollownet serve --state state --http-port 8080 --https-port 8443 --dns-port 5353
```

Fetch a site with the lab root, then run the self-audit:

```bash
curl --cacert state/pki/root/root.crt \
  --resolve wikipedia.org:8443:127.0.0.1 \
  https://wikipedia.org:8443/
hollownet audit --port 8443
```

Ports 80, 443, and 53 need root or the low-port bind capability. The compose file builds the image locally. The release workflow also publishes tagged images to the GitHub Container Registry.

Each lab client needs two settings: the Hollownet address as its DNS server, and the lab root in its trust store. The service serves the root at `http://<any name>/_hn/root.crt`, so a client with the right DNS server downloads the trust anchor from the simulation itself.

{{< figure src="hollownet-quickstart.gif" alt="Terminal demo creating a certificate authority, starting Hollownet, fetching two sites, comparing certificates, and running an audit" caption="The quick start ends with a passing audit and two sites under one lab authority" >}}

## How a request is answered

Each request is resolved by the first match:

1. A built-in path under `/_hn/`, such as the root certificate, health check, or catalog.
2. A mirrored file at the exact URL.
3. A redirect the real site issued, when one was recorded.
4. Another mirrored page of the same site, so an unmirrored URL lands somewhere useful.
5. A generated page for any other name.

No URL returns an error page. A page with too few links gains a related-links block, and every generated page carries at least five outbound links.

## Generated sites and per-site certificates

The renderer treats a page as a pure function of the seed, host, path, and query. The same URL always shows the same page, and **`--seed`** changes the whole web. Unknown names get a stable category from a hash, so a bot sees a consistent site instead of a random layout on each visit.

The certificate model matters for browser tests. The deployment creates a root and an issuing authority. A site certificate covers the apex, `www`, and each subdomain seen, and the issuer reissues when a new subdomain appears. Certificates last 397 days, and the root is backdated two days to tolerate a client clock behind the service.

**One site holds up to 50 names on its certificate.** Past this limit, the issuer adds a wildcard for the site's own subdomains and stops reissuing for new names. The wildcard stays scoped to this site. No shared wildcard spans unrelated domains.

For DNS background, the site's guide to [how DNS works](/articles/how-does-dns-work/) covers the query path and record types behind this responder.

## Mirror real sites

The crawler turns a real site into a pack. Run the crawler on a machine with internet access, then copy the pack folder to the service host. The service loads new packs within five seconds.

```bash
python3 -m pip install ".[scrape]"
python3 -m playwright install --with-deps chromium
hollownet crawl acme.com --depth 3 --max-pages 150
```

The crawler follows same-site links breadth-first and stops at the first cap: pages per site, storage per site, total storage, or time. Rendered pages are saved as static snapshots with scripts removed. Images, styles, and fonts keep their original URLs, so no link rewriting is needed inside the simulation. Login, account, cart, and checkout paths are not crawled.

A rerun skips sites with an existing pack, so a stopped crawl resumes with the next site. **`--refresh`** crawls a site again. Segment streams such as HLS and DASH have no single file, so the crawler skips the video and keeps the poster image.

Packs hold other people's content. Keep `packs/` out of public repositories, publish tools and generated sites only, and use mirrored content inside your own isolated lab. The repository already ignores the pack folder.

## Connectivity checks and per-site latency

A client with no internet path often shows a warning or a captive-portal popup. Hollownet answers the probes operating systems and browsers use to decide whether a connection works:

- Windows NCSI, including the DNS answer for `131.107.255.255`.
- Chrome and Android `generate_204` endpoints.
- Firefox `detectportal` endpoints.
- Apple `captive.apple.com` and alternate Apple hosts.
- Ubuntu and KDE probes.

The result is a lab client reporting a normal connection. Latency controls then make the traffic less uniform. **`--min-latency-ms`** and **`--max-latency-ms`** give each host a stable delay. **`--latency-jitter-ms`** varies each response, and **`--latency-vary`** gives each site its own profile.

{{< figure src="hollownet-connectivity-checks.gif" alt="Terminal demo showing Hollownet answering operating system connectivity probes and applying per-site latency" caption="Connectivity probes return the answers real clients expect, and latency options vary the flow" >}}

## The in-environment control panel

Shell access is not always available inside a lab. The control panel moves three jobs into the browser at `hollownet.net`:

- **Issue a certificate for any name.** The panel signs the certificate with the deployment authority and returns the certificate and key for another service in the lab.
- **Set a DNS record.** A name points at any address in the environment, and the responder reads the record live.
- **Upload a payload.** Set a download likelihood from 0 to 100. Links to the payload appear on generated pages at this rate, so a crawling bot finds the file at random.

{{< figure src="hollownet-control-panel.gif" alt="Hollownet control panel issuing a certificate, adding a DNS record, and uploading a payload with a download likelihood" caption="The panel keeps certificates, DNS records, and payload weights inside the simulation" >}}

The payload limit is 16 MiB, and the panel stores input under the state folder. This behavior differs from the rest of the service, which reads and discards request bodies. The panel is on by default, moves to another host with **`--control-host`**, and turns off with **`--no-control`**.

*The panel lets any visitor issue certificates, set DNS, and host files. Keep the panel on an isolated network.*

## Routed topology and the full lab

A flat lab hides routing behavior. The `plan` and `router` commands generate a routed internet from the addresses recorded in crawled packs:

```bash
hollownet plan --mode reserved --out state/address-plan.json
hollownet router --plan state/address-plan.json \
  --out lab/router/generated --transit 3 --content 4
docker compose -f lab/router/compose.yaml up -d
```

The generator builds an edge router, transit routers, and content routers with eBGP in the private AS range from 64512. Each content router advertises the site prefixes it owns. A traceroute from a client then crosses several hops and distinct autonomous systems before reaching a site.

{{< figure src="hollownet-bgp-routing.gif" alt="Terminal demo generating an FRR topology and two autonomous systems exchanging routes over eBGP" caption="The routed topology runs as containers or as FRR on the lab edge guest" >}}

The full lab under `lab/` uses OpenTofu, Packer, and Ansible on Proxmox VE. Two isolated bridges carry the service, an edge router, and clients. No bridge has an uplink, which is what makes real-address mode safe. The [home lab build guide](/articles/how-to-build-cost-effective-and-secure-home-lab-for-testing-and-learning/) covers the hardware side of a setup like this.

## Hand a bot driver a start list

The service exposes every start URL as JSON:

```bash
curl http://HOLLOWNET/_hn/catalog.json
```

```json
[{"url": "https://harborline-news.com/", "title": "Harborline News", "category": "news", "real": false}]
```

Feed those URLs to a crawler, a desktop activity simulator, or any bot driver. From any page, a bot clicking links keeps finding pages. Generated site forms accept nothing and store nothing, and a POST returns a redirect to a page.

## What the project is used for

- **Malware detonation.** Give a sample a realistic browsing session with working HTTPS, DNS, and links, without a path to the internet.
- **Bot and crawler testing.** Measure how a detector or crawler behaves against sites changing category, layout, and latency.
- **Proxy, DNS, and TLS client tests.** Exercise a client against per-site certificates, custom DNS answers, and a routed path.
- **Red-team and phishing simulations.** Stage an operator page or a controlled payload at an exact URL inside an isolated exercise.
- **Browser policy work.** Test trust stores, captive-portal behavior, and DNS settings against a known service.

## Safe use and limits

**Isolation is the first control.** A client trusting the Hollownet root accepts any certificate signed under it. One leaked root key lets an attacker impersonate sites to those clients. Move the root key off the service host after `pki init`, or start with `--discard-root-key` on a hardened host.

**The control panel stores input.** Keep the service and the panel on a lab network with no route to the internet. Pair the lab with [VLAN segmentation](/articles/homelab-vlan-segmentation-plan/) when clients share physical infrastructure with production systems.

**The built-in front speaks HTTP/1.1.** Use the optional Caddy compose file for HTTP/2 and HTTP/3. Chrome refuses locally added roots on QUIC, so the browser guide disables QUIC in Chrome and uses HTTP/2 there.

**Generated text is filler.** The pages look right at a glance, and the wording reads as filler up close. Do not use generated pages as evidence of real content.

**Applications with their own pins fail.** Browsers are the supported clients. A desktop app or mobile app with a private pin set ignores the system trust store.

## Project status

Hollownet is Apache-2.0. The repository ships unit, regression, golden, and browser tests, plus CI for lint, coverage on Python 3.10 through 3.15, container scans, CodeQL, dependency review, secret scanning, and OpenSSF Scorecard. The `audit` command provides a repeatable check against a running service.

Start with the [README](https://github.com/simeononsecurity/Hollownet#readme), [setup guide](https://github.com/simeononsecurity/Hollownet/blob/main/docs/setup.md), and [design note](https://github.com/simeononsecurity/Hollownet/blob/main/docs/design.md).

The repository is at [github.com/simeononsecurity/Hollownet](https://github.com/simeononsecurity/Hollownet).
