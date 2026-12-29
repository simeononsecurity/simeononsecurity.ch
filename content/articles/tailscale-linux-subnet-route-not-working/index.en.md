---
title: "Fix an Approved Tailscale Subnet Route on Linux"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Fix an approved Tailscale subnet route on Linux. Check client route acceptance, access policy, and the return path."
genre: ["Networking", "Network Security", "Self-Hosted"]
tags: ["Tailscale", "Subnet Router", "Linux", "Routing", "Access Policy"]
cover: "/img/cover/tailscale-linux-subnet-route-not-working.webp"
coverAlt: "A client screen reaches a service through a gateway with a marked network route."
coverCaption: "Check the route on the Linux client before debugging the service."
---

Your subnet route shows **approved** in Tailscale, but your Linux client still fails to reach a private web service. Which check comes first? See where Linux sends traffic for the exact target. Enable **subnet route acceptance** on the enrolled client if needed, then test access to one service and record its response.

<!--more-->

## Key Takeaways

- Check the **exact prefix** approved on the subnet router.
- Confirm the Linux client selects **tailscale0** for the target in this kernel-mode example.
- Test **one service**. If the route is present, trace the policy, router and return path.

## Before You Begin

Use an enrolled Linux client, a subnet router, and a known service on a network you administer. You need permission to change the client setting. Ask the tailnet or network owner to review policy or router settings outside your role. Allow about 15 minutes for client-side checks once the service is known to work.

This example uses kernel-mode networking, one IPv4 route, and an authorized HTTP health endpoint with no credentials. Replace the documentation prefix `192.0.2.0/24` and service address `192.0.2.40` with your lab values. The checks describe expected results.

{{< figure src="linux-subnet-route-path.webp" alt="The Linux client sends a service check through the subnet router to the private service, which returns its response along the routed path." caption="Example data path. The approved prefix, Linux route, access policy, and return traffic each need a separate check." >}}

## Check Approval and Linux Route Acceptance

[Tailscale’s route injection guide](https://tailscale.com/docs/reference/route-injection) describes four conditions. A router advertises a prefix, an administrator approves it, the control plane distributes it, and the client accepts subnet routes. Approval and access policy are separate decisions.

On the **Linux client**, run these checks first. In the admin console, confirm the expected router is online and the exact prefix is approved.

~~~bash
tailscale status
ip -4 route get 192.0.2.40
~~~

For the worked example, an approved route is absent or unused before the change, so the lookup does not select `tailscale0`. Record the initial service response using the command in the next section. If this client should receive the tailnet’s approved subnet routes and route acceptance is off, enable it. Check the other approved routes first because the setting applies to the whole client.

~~~bash
sudo tailscale set --accept-routes
ip -4 route get 192.0.2.40
~~~

Expect the second lookup to select `dev tailscale0`. If the lookup stays on a LAN interface, inspect the active rules and routes with `ip -4 rule show` and `ip -4 route show table all`. A local or more specific route for the same destination can affect selection. Compare the output before changing other routes or accepting a different prefix.

## Test One Service Through the Route

On the **Linux client**, request the same endpoint before and after the change. Use your known, approved URL. This example uses a plain HTTP listener on the lab network and bypasses any configured shell proxy so the request follows the client’s route.

~~~bash
curl --noproxy '*' -fsS --max-time 5 \
  http://192.0.2.40/health
~~~

In the example, the first route points elsewhere and the service request times out. After the route points through `tailscale0`, the expected response is `ok`. Record both the selected interface and the service response. A timeout alone does not identify which layer failed.

## Trace a Route With No Response

| What the checks show | Next check |
|---|---|
| Approved prefix, unexpected client interface | Verify route acceptance, exact destination and overlapping prefixes. |
| Correct interface, router offline | Check the router’s enrollment, key state and link to the subnet. |
| Correct interface, service works from the router only | Check tailnet policy for the client identity and exact destination protocol and port. Check router forwarding and host firewall rules. |
| Server sees the request, client receives no response | Check the return path and whether source NAT is enabled on the router. |

[Tailscale’s subnet router guide](https://tailscale.com/kb/1019/subnets) explains that routers use **source NAT** by default. In that mode, the destination sees the router’s subnet-side address. If an administrator disabled source NAT on a Linux router, verify that the destination network routes replies for the Tailscale client back through that router. Keep existing access limits when testing.

## Next Steps

Record the prefix, selected interface, test target and response before applying a wider change. If the service works but the connection stays slow, use the [Tailscale relay troubleshooting guide](/articles/why-tailscale-uses-a-relay/) to check the separate peer-connection path.
