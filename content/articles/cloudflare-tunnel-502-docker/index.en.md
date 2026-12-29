---
title: "Fix Cloudflare Tunnel 502 Bad Gateway Errors in Docker"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Diagnose Cloudflare Tunnel 502 errors from Docker and verify the origin hostname, port, HTTP scheme, and TLS trust."
genre: ["Networking", "Self-Hosting"]
tags: ["Cloudflare Tunnel", "502 Bad Gateway", "Docker Compose", "cloudflared", "origin TLS"]
cover: "/img/cover/cloudflare-tunnel-502-docker.webp"
coverAlt: "A gateway and server stack with a break in the network connection between them."
coverCaption: "Follow the request from the connector to the local service."
---

Your Cloudflare Tunnel shows **Healthy**, but the browser says **502 Bad Gateway** and the connector logs **Unable to reach the origin service**. Which connection failed? For this exact error, start with the link from `cloudflared` to your app. Probe the service from the connector's Docker network, then verify the public route after the fix.

<!--more-->

## Identify the Failed Connection

The **connector** is the `cloudflared` process. The **origin** is the app the connector forwards to. Cloudflare's [common tunnel errors](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/troubleshoot-tunnels/common-errors/) distinguish the origin-reachability 502 from **error 1033**, which means Cloudflare found no healthy connector to receive the request. A 502 returned by the app or its local proxy needs its own diagnosis.

Open the published hostname route and record its **Service URL**. Load the failing page, then check the corresponding connector log. If your Compose service is named `cloudflared`, use:

```bash
docker compose logs --since 5m cloudflared
```

Look for the dial target and the first specific error on the failed request. An app loading from the Docker host's browser proves the host reaches the app. A connector in a separate container has its own loopback and network memberships. Keep tokens and credential or header values out of any shared log excerpt. For tunnel setup and connector administration, see [Setting Up Cloudflare Tunnels](/guides/how-to-setup-and-use-cloudflare-tunnels/).

## Probe from the Docker Network

For two services on the same Compose network, use the app's **service name and container port**. If the service is named `app` and listens on port `80`, a peer container uses `app:80` even if Docker maps host port `8080` to it. Inside `cloudflared`, `127.0.0.1` refers to `cloudflared`'s own network namespace in this setup. See [Networking in Compose](https://docs.docker.com/compose/how-tos/networking/).

Use this illustrative practice file in a new directory. Neither service publishes a host port, and the exercise requires no tunnel token, hostname, or Cloudflare account. The commands below show expected outcomes for the documented configuration.

```yaml
services:
  app:
    image: nginx:alpine
  probe:
    image: curlimages/curl:8.17.0
    profiles: [diagnostic]
```

Save the file as `compose.yaml` and start the app. Run each probe command separately. The first two failures are intentional. The third probe should return HTTP `200` after NGINX starts. The probe joins the same default network as the app.

```bash
docker compose -p tunnel-502-demo up -d app
docker compose -p tunnel-502-demo run --rm --no-deps probe -fsS -o /dev/null -w '%{http_code}\n' --max-time 5 http://app:8080/
docker compose -p tunnel-502-demo run --rm --no-deps probe -fsS -o /dev/null -w '%{http_code}\n' --max-time 5 https://app:80/
docker compose -p tunnel-502-demo run --rm --no-deps probe -fsS -o /dev/null -w '%{http_code}\n' --max-time 5 http://app:80/
```

| Request | Expected result |
|---|---|
| `http://app:8080/` | Connection fails because this app listens on port 80. |
| `https://app:80/` | TLS handshake fails against the HTTP listener. |
| `http://app:80/` | HTTP `200` from the default NGINX page, after the app starts. |

This example checks the underlying connection. Your tunnel's final verification uses its published hostname. Stop the practice project with `docker compose -p tunnel-502-demo down` from the same directory.

In your own stack, attach the diagnostic service to the **same relevant named network as the connector**. A similarly named network in another Compose project is a different network. If the origin runs on the Docker host or another machine, test its address from the connector's network and check the listener's bind address. Probe a known safe path. A `401` or `403` proves an HTTP service answered and still leaves app authorization to check.

## Correct the Route

| What the probe or log shows | What to check |
|---|---|
| Service name fails to resolve | Check the Compose service name, network aliases, and shared network. |
| Connection refused or times out | Check whether the origin runs, where the service binds, which port listens, and whether the network permits the path. |
| HTTP answers but HTTPS fails on the same port | Compare the Service URL scheme with the actual origin listener. |
| `x509` reports a name mismatch | Use the name on the certificate as the expected origin server name. |
| `x509` reports an unknown authority | Verify the issuer and supply the trusted CA certificate to the connector. |

For an HTTPS origin, follow [Cloudflare's HTTPS origin guidance](https://developers.cloudflare.com/tunnel/troubleshooting/https-origins/). Set **Origin Server Name** when the Docker service name differs from the name on the certificate. If the issuer is private, configure **CA Pool** with the trusted CA certificate in a path readable inside the connector container. In a locally managed ingress rule, these fields are `originRequest.originServerName` and `originRequest.caPool`. Keep TLS verification enabled. A private CA file fixes trust errors. The expected server name fixes a name mismatch.

Record the old route and change only the field identified by the probe. Retest the local path, load the published hostname, and check the connector log for the new request. For an app behind Cloudflare Access, verify the expected sign-in flow and then the intended response as an authorized user. If the new route points at the wrong app, restore the previous route and recheck the service name, port, and response body.
