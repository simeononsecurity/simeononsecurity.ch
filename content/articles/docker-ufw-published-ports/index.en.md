---
title: "Why UFW Misses Published Docker Ports and How to Restrict Access"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Restrict published Docker ports with a Compose loopback binding and verify access from the host and a second device."
genre: ["Linux Security", "Self-Hosting"]
tags: ["Docker", "UFW", "Docker Compose", "published ports", "loopback binding", "Ubuntu"]
cover: "/img/cover/docker-ufw-published-ports.webp"
coverAlt: "A server stack connected to an allowed path and a second path marked with a lock."
coverCaption: "Choose which host address publishes the container port."
---

A web container answers from a second device even though your Ubuntu host has **UFW** enabled. Why does the published Docker port still respond? Docker's bridge port-publishing rules handle this traffic before the chains UFW uses for ordinary host access. If only a host process needs the app, bind the port to loopback. Then verify access from the host and a second device.

<!--more-->

## Why the Published Port Behaves Differently

**UFW** is Ubuntu's Uncomplicated Firewall. In this example, a Linux Docker Engine uses bridge networking with the iptables backend. Docker's [packet filtering documentation](https://docs.docker.com/engine/network/packet-filtering-firewalls/) explains how published-port traffic is diverted in the NAT table before reaching the `INPUT` and `OUTPUT` chains UFW uses. Use Docker's published address and reachability tests to assess this path.

A Compose mapping of `8080:80` publishes container port `80` on host port `8080`. By default, the mapping has no specific host-address restriction. A mapping of `127.0.0.1:8080:80` asks Docker to publish on IPv4 loopback only. See Docker's [port publishing documentation](https://docs.docker.com/engine/network/port-publishing/).

Docker documents a same-layer-2 exception for versions **earlier than 28.0.0**, where a nearby host might still reach a loopback publication. Check your engine version first.

The example uses Docker Engine 28.0 or newer with default bridge routing. Verify your actual paths when IPv6, direct routing, a reverse proxy, or a VPN is in use.

## Set Up the Two-Device Check

Use a disposable Ubuntu host and a second device on a private test LAN you administer. The example uses a default NGINX page, contains no application data, and changes no host firewall policy. Before running the example, replace the placeholder `192.0.2.10` with the Docker host's address on the isolated test network. Pick an unused port if `8080` is already taken.

Save this file as `compose.yaml` in an empty directory on the test host:

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      # Use the Docker host's address on the isolated test network.
      - "192.0.2.10:8080:80"
```

```bash
docker version --format '{{.Server.Version}}'
docker compose -p ufw-binding-demo up -d
docker compose -p ufw-binding-demo port web 80
```

The final command should show the chosen LAN address and host port. Use your actual test-host address as the destination in the curl command below. Run the same request from the Docker host and from the second device. A known-good initial response confirms the second device has a route to the test host.

```bash
curl --noproxy '*' -fsS -o /dev/null -w '%{http_code}\n' --max-time 5 http://192.0.2.10:8080/
```

For this example, the expected response is `200` after NGINX starts. If the second device already fails, confirm network connectivity and the published address before interpreting the next check.

## Bind the Port to Loopback

Replace the mapping under `ports` with:

```yaml
      - "127.0.0.1:8080:80"
```

Apply the change and confirm the published address:

```bash
docker compose -p ufw-binding-demo up -d web
docker compose -p ufw-binding-demo port web 80
```

Repeat the LAN request from both devices. From the Docker host, also request `http://127.0.0.1:8080/` with the same curl options. Each device's `127.0.0.1` address points to itself. Use the Docker host's LAN address from the second device.

| Request source and destination | Before | After |
|---|---|---|
| Docker host to its LAN address | HTTP `200` | No connection to the demo app |
| Second device to the host LAN address | HTTP `200` | No connection to the demo app |
| Docker host to `127.0.0.1:8080` | No connection to the demo app | HTTP `200` |

These are expected outcomes for the example. A refusal or timeout from the second device is useful only when the host still serves the expected page on loopback. If the second device still reaches the page, recheck the published address and whether a second service, an interface, or a separate proxy exposes the app.

## Keep Internal Apps Off Host Ports

When only another container needs the app, remove the `ports` block. On a shared Compose network, a peer uses `web:80`, as described in [Docker's Compose networking guide](https://docs.docker.com/compose/how-tos/networking/). A host-based proxy instead needs the loopback publication. For a proxy in another container, join only the intended services to the required network and verify the proxy route.

If the host also publishes the service on IPv6, inspect and verify the IPv6 binding independently. Add an explicit `[::1]` loopback binding only for a local IPv6 client.

Record the before-and-after address and results, then stop the demo with `docker compose -p ufw-binding-demo down`. See the [Docker hardening guide](/articles/how-to-secure-your-docker-and-kubernetes-environment/) for the rest of the container setup.
