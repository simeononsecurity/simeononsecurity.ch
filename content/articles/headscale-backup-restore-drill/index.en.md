---
title: "Back Up and Restore Headscale on a Replacement Host"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Back up Headscale on SQLite, restore to an isolated host, and test reconnects, DNS, routes, policy, and rollback."
genre: ["Network Security", "Self-Hosted"]
tags: ["Headscale", "SQLite", "disaster recovery", "subnet routing"]
cover: "/img/cover/headscale-backup-restore-drill.webp"
coverAlt: "Two server chassis with a protected database copy moving to the replacement chassis."
coverCaption: ""
---

Your Headscale server fails. Will registered devices reconnect after you move the SQLite backup to another host? Restore the database, configuration, and server keys together. Then bring up the original control URL on an isolated replacement and verify the devices against a baseline.

This Headscale backup and restore drill gives you a recovery time, a list of checks your replacement passed, and a rollback result. Use lab data and pre-enrolled lab clients so the exercise stays off your production tailnet.

## Set up the recovery drill

Use two Linux hosts or VMs with the same Headscale release, a control hostname reserved for the lab, and a trusted TLS certificate for the hostname. Match the replacement's service user and group IDs to the source if you plan to preserve numeric ownership. Record the version and your installation type. The commands below assume a standard Linux package with systemd. For containers, stop the Headscale container and back up the mounted configuration and data on the host. [Headscale installation requirements](https://headscale.net/stable/setup/requirements/)

Keep both servers, the clients, the subnet router, and the test service in an isolated lab. Place the test service on a subnet with no direct path from the clients. Restrict access to external infrastructure. Use a lab relay if your topology needs one. Enroll the two test clients and the subnet router on the source first. Leave their local Tailscale state intact throughout the drill.

Before stopping the source, record each node's **ID and tailnet IP**, the MagicDNS name of a peer, and one approved subnet route. Confirm one client reaches the listening service and the other is denied. From the denied client, confirm a separate permitted probe to the same backend through the router, such as a request to a second port. Repeat all three probes after cutover and rollback.

## Back up SQLite and the server identity

Keep the **matching backup set** together. Find paths in the running installation's configuration before creating the archive.

| Include | What to check |
|---|---|
| SQLite and data directory | The configured database path, journal files if present, and the Noise key. Include the embedded relay key if enabled. |
| Configuration and policy | Include a file-based policy and any extra DNS records file. Database-mode policy travels with SQLite. Capture referenced files outside the standard directories separately. |
| Endpoint dependencies | Keep the reverse proxy configuration, trusted TLS material or issuance procedure, and the lab DNS record. Document service overrides, firewall rules, and who owns each dependency. |

[Headscale's backup instructions](https://headscale.net/stable/setup/upgrade/) use a stopped service and copy both standard directories. Stop any other writer, too. In SQLite write-ahead logging mode, a committed change might still live in the WAL. Keep a remaining WAL beside its matching database. [SQLite write-ahead logging](https://sqlite.org/wal.html)

On the source, use an account with sudo access. These commands create a private directory and archive the standard paths. If a backed-up path is a symlink, capture its target too. The backup commands stop on failure. If they fail after stopping Headscale, investigate and start the source again before rescheduling the drill.

```bash
(
  set -e
  umask 077
  backup_dir=$(mktemp -d)
  printf '%s\n' "$backup_dir"
  sudo systemctl stop headscale
  sudo tar --numeric-owner -C / -cpf - etc/headscale var/lib/headscale \
    > "$backup_dir/headscale.tar"
  cd "$backup_dir"
  sha256sum headscale.tar > headscale.tar.sha256
  tar -tf headscale.tar
)
```

Check the archive listing against your inventory. Store the archive, checksum, and any separate dependencies off-host in encrypted storage with restricted access. A checksum detects accidental changes when you compare it to a trusted copy. The archive contains private keys and any credentials stored in the copied files. Keep the source stopped for this cutover and retain its original state for rollback.

## Restore to the replacement host

Start the recovery timer when you declare the source unavailable. Include archive retrieval and replacement preparation in the timer if they happen after that point. Record whether the replacement was already provisioned.

1. Copy the backup set to a private directory on the isolated replacement. Install the same Headscale version. Some Headscale upgrades migrate the database, so schedule a version change as a separate exercise. [Headscale upgrade order](https://headscale.net/stable/setup/upgrade/)
2. Stop Headscale on the replacement. Move its initial `/etc/headscale` and `/var/lib/headscale` directories aside if present. Restore into empty destinations so old database or journal files cannot mix with the restored set.
3. On the replacement, run the following from the private directory holding the backup. Extraction runs only if checksum verification succeeds.

   ```bash
   sha256sum -c headscale.tar.sha256 &&
     sudo tar --numeric-owner -C / -xpf headscale.tar
   ```

4. Restore the external dependencies. Confirm ownership and access under the replacement's service account, including write access to the SQLite directory. Confirm the configured keys and policy exist. The [Headscale configuration guide](https://headscale.net/stable/ref/configuration/) shows how to find the version-matched settings. While Headscale is stopped, copy the restored database directory to a separate writable location and run `PRAGMA quick_check;` on the copy with the SQLite CLI. Expect `ok`.
5. Point the **lab-only control DNS record** to the replacement. Keep the same `server_url` and keep the source out of the endpoint. Allow time for cached DNS answers to expire within your lab.
6. On the replacement, validate the configuration and start Headscale. Stop and investigate if either command fails.

   ```bash
   sudo headscale configtest &&
     sudo systemctl start headscale
   ```

7. Verify from the clients that the control hostname reaches the replacement and its TLS certificate is trusted. Then inspect the replacement's logs and node and route lists. The database integrity check and these server commands give you an initial view. The client probes establish whether the restored network works.

   ```bash
   sudo journalctl -u headscale -n 50 --no-pager
   sudo headscale nodes list
   sudo headscale nodes list-routes
   ```

## Check reconnects, DNS, routes, and policy

Use both pre-enrolled clients. Restart their Tailscale daemons if needed to force fresh sessions, without logging out or re-enrolling. Record any client action you needed. Clients cache network state, so existing peer traffic and policy sometimes survive a control server outage. Confirm new control sessions on the replacement before counting reconnects. [Tailscale coordination outage behavior](https://tailscale.com/docs/reference/coordination-server-down)

| Check | Evidence to record |
|---|---|
| **Reconnect** | The replacement shows fresh client activity. Compare the original node IDs and IPs. Record reconnects out of total clients and whether anyone needed to sign in again. |
| **DNS** | Run `getent ahostsv4` with the peer's full MagicDNS name from a Linux client. Compare the answer with the recorded peer IP. If you use split DNS or extra records, query one of each. [Headscale DNS](https://headscale.net/stable/ref/dns/) |
| **Subnet route** | Compare approved and serving prefixes with `headscale nodes list-routes`. From the allowed client, request the application behind the router and check the response body. Linux clients need route acceptance enabled. [Headscale subnet routes](https://headscale.net/stable/ref/routes/) |
| **Access policy** | Start a new connection to the same listening service from each client. The allowed request should succeed and the denied request should fail within your chosen timeout. Confirm the denied client's route and a separate permitted probe before treating the failure as a policy result. [Headscale access policy](https://headscale.net/stable/ref/policy/) |

For a service check, use a test URL behind the router with a known response. Replace the example address and port with your lab values. Run from each client and record the result. A timeout by itself leaves the cause open.

```bash
curl --fail --silent --show-error --max-time 5 http://192.0.2.10:8080/health
```

Stop the recovery timer after all required checks pass. Record the archive timestamp and the last known change in the source. Review what happened after the snapshot, especially node removals, new enrollments, route approvals, policy edits, and key rotations. Apply the required corrections before exposing any restored production service.

## Roll back to the original host

Start a separate timer when you decide to roll back. Stop the replacement and remove it from the lab endpoint. Restore the DNS record or proxy target to the original host and start the original service with its retained data. Wait for cached endpoint DNS answers to expire. Confirm fresh control sessions on the original instance and repeat the DNS, route, and policy probes before stopping the rollback timer.

If the original host is gone, returning the DNS record to that host won't recover service. Use another clean host with the saved backup set and matching software. If the replacement accepted changes after cutover, reconcile them before switching back. Keep only one server serving the control endpoint during the handoff.

## Record the drill result

On December 29, 2026, I ran the drill with Headscale v0.29.9, SQLite, and Tailscale v1.106.6. I used separate network namespaces and data directories for the original and replacement in one offline Linux VM. A floating IP kept the HTTP control URL unchanged. I restarted Tailscale on the enrolled nodes with their local state intact.

| Check | Observed result |
|---|---|
| Client reconnects | 3 of 3 nodes reconnected in each direction. Both clients and the subnet router kept their node IDs and tailnet IPs, with no new sign-in. |
| MagicDNS | Both clients resolved the router's full MagicDNS name to its original tailnet IP after restore and rollback. |
| Subnet route | The restored prefix was still approved and serving. The permitted client reached the application behind the router after both switches. |
| Access policy | The denied client timed out on the restricted port and reached a permitted port on the same backend after both switches. |
| Recovery time | **36.01 seconds** from declaring the outage to passing all replacement checks. The archive checksum and SQLite integrity check also passed. |
| Rollback result | **72.12 seconds** to return to the original instance and pass the same checks. |

These times come from one complete run with a preprovisioned replacement and a local archive. A shorter lab timeout ended an earlier run during routed TCP checks. The lab queried MagicDNS directly. Host resolver integration, endpoint DNS changes, TLS, and relay forwarding require separate checks.

Keep the recovery and rollback times with the backup inventory and the probe results. Repeat the same checks in your next drill. Compare durations and look for gaps in coverage. If you're choosing who should operate the control plane, see the [Tailscale and Headscale comparison](/articles/tailscale-vs-headscale-comparison-guide/).
