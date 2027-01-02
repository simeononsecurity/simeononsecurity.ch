---
title: "CompTIA Network+ N10-009: DHCP, DNS Troubleshooting, and Secure Time"
date: 2023-07-04
lastmod: 2027-01-02
toc: true
draft: false
description: "Diagnose failed DHCP leases and cached DNS misses. Verify DNSSEC over encrypted DNS and check time sources with NTS."
genre: ["CompTIA Network+", "N10-009", "Networking", "Certification Course"]
tags: ["CompTIA Network+", "N10-009", "Network Services", "network lab", "network troubleshooting", "exam prep"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "A cartoon illustration showcasing various network components and cloud connectivity options"
coverCaption: "Unlock the Power of Network Services and Cloud Connectivity"
---

[Click Here to Return To the Network Plus Course Page](/network-plus-start)

## Introduction

In the world of networking, various services, connectivity options, and architectural frameworks play a crucial role in establishing efficient and reliable communication. This article will explore three essential network services, namely Dynamic Host Configuration Protocol (DHCP), Domain Name System (DNS), and Network Time Protocol (NTP). We will delve into their functionalities, discuss basic corporate and datacenter network architecture, and provide an overview of cloud concepts and connectivity options.

## DHCP: Simplifying Network Configuration

{{< youtube id="e6-TaH5bkjo" >}}

**Dynamic Host Configuration Protocol (DHCP)** is a network service that automates the assignment of IP addresses and network configuration parameters to devices connected to a network. By dynamically assigning IP addresses, DHCP simplifies the process of network configuration, especially in large-scale environments.

### Scope and Exclusion Ranges

A DHCP scope defines a range of IP addresses that can be assigned to devices. Within a scope, exclusion ranges can be defined to reserve specific IP addresses for static assignment or prevent them from being allocated to devices dynamically.

### Reservation and Dynamic Assignment

A DHCP reservation associates an address with a client identity, such as a printer that still requests a lease. An exclusion leaves an address out of the dynamic pool for a separately configured device. Verify that the actual lease matches the intended reservation.

On the other hand, dynamic assignment involves allocating available IP addresses from the DHCP scope to devices requesting network connectivity. Dynamic assignment is useful for devices that do not require a fixed IP address.

### Lease Time and Scope Options

When a device obtains an IP address from a DHCP server, it does so for a specific period called the lease time. Lease times can be customized to meet the requirements of the network environment. Additionally, DHCP scope options can be configured to provide additional parameters, such as DNS server addresses and default gateways, to the devices.

### DHCP Relay and IP Helper/UDP Forwarding

A DHCP relay forwards messages between clients and servers on different subnets. In a basic IPv4 design, the server uses the relay gateway address, `giaddr`, to identify the client subnet and choose an address pool. Use the received relay address and the selected scope to distinguish an incorrect relay or pool from a server without available leases. [RFC 2131, section 4.3.1](https://www.rfc-editor.org/rfc/rfc2131#section-4.3.1)

## DNS: Translating Names into IP Addresses

{{< youtube id="mpQZVYPuDGU" >}}

**Domain Name System (DNS)** is a critical network service that translates human-readable domain names into their corresponding IP addresses, allowing devices to locate and communicate with each other across the internet and other networks.

### Record Types and Global Hierarchy

DNS utilizes various record types to manage different types of information. These include:

- **Address (A)**: Maps a domain name to an IPv4 address.
- **AAAA**: Maps a domain name to an IPv6 address.
- **Canonical name (CNAME)**: Provides an alias or alternative name for an existing domain name.
- **Mail exchange (MX)**: Specifies the mail server responsible for accepting email messages for a domain.
- **Start of authority (SOA)**: Contains administrative information about a DNS zone.
- **Pointer (PTR)**: Performs reverse DNS lookup, mapping an IP address to a domain name.
- **Text (TXT)**: Stores arbitrary text data associated with a domain.
- **Service (SRV)**: Defines the location of specific services within a domain.
- **Name server (NS)**: Indicates the authoritative DNS servers for a domain.

These records are organized in a global hierarchy. Root servers are authoritative for the root zone and refer resolvers to name servers for top-level domains such as .com and .org. Those servers in turn refer resolvers to the delegated domains.

### Internal vs. External DNS and Zone Transfers

DNS can be categorized into internal and external DNS. Internal DNS handles name resolution within an organization's private network, while external DNS manages resolution for publicly accessible domains.

Zone transfers are mechanisms used to replicate DNS zone data between authoritative name servers. These transfers ensure consistent and up-to-date information across multiple DNS servers.

### DNS Caching and Time to Live (TTL)

DNS caches store recent answers to reduce repeat queries. The record TTL sets how long ordinary caches may reuse an answer. If the record changes, clients may still see a previously cached answer until its TTL expires. Check authoritative answers separately from recursive cache results.

### Reverse DNS and Recursive Lookup

Reverse DNS, also known as reverse lookup, is the process of resolving an IP address to its corresponding domain name. Recursive lookup refers to the DNS query process where a DNS resolver traverses the DNS hierarchy to obtain the IP address associated with a given domain name.

## NTP: Synchronizing Network Time

**Network Time Protocol (NTP)** is a networking protocol that ensures accurate time synchronization across devices and networks. Precise timekeeping is vital for numerous network functions, including authentication, logging, and coordination between systems.

### Stratum and Time Sources

NTP stratum describes distance through the synchronization hierarchy. A primary stratum 1 server connects to a reference clock, such as a GNSS receiver. Servers synchronized through NTP advertise one level higher than their upstream source. Stratum is not a measurement of current clock error. Check offset, delay and source health as well. [NTPv4 specification](https://www.rfc-editor.org/rfc/rfc5905)

### Clients and Servers

In an NTP infrastructure, clients query NTP servers to obtain accurate time information. NTP servers maintain accurate time references and provide synchronization services to clients.

### Verify an authenticated time source {#verify-authenticated-time-source}

Use these supplied records. The site's policy requires an authenticated Network Time Security (NTS) sample and an absolute clock offset of at most 10 ms. Source A reports a 2 ms offset. Its NTS key establishment succeeded, but its latest sample has no verified NTS authentication. Source B reports an 8 ms offset and a valid authenticated time sample.

Choose source B. Both offsets meet the limit, but only B meets both checks. A successful key exchange prepares the client for NTS. The client still needs to verify the authentication on the NTP time sample it uses.

In your retest record, save the selected source, the observed offset, and the authentication result for the same sample. If a record is missing, leave the time source unverified. [Network Time Security specification](https://www.rfc-editor.org/rfc/rfc8915)

After a link interruption, B’s last authenticated sample predates the outage. Its newest sample shows an offset of 4 ms, with no verified authentication result. Leave B unverified until a fresh, authenticated sample meets the 10 ms limit. Record the sample time with its offset and authentication result.

## Corporate and Datacenter Network Architecture

{{< youtube id="23H0nA-_4YE" >}}

To ensure efficient and scalable network operations, organizations often implement specific architectural frameworks. Two commonly used network architectures are the three-tiered architecture and the spine and leaf architecture.

### Three-Tiered Architecture

The three-tiered architecture comprises the following layers:

1. **Core**: The core layer provides high-speed connectivity between different parts of the network and serves as the backbone for data transmission.
2. **Distribution/Aggregation Layer**: The distribution layer aggregates connections from access layer switches and provides policy enforcement, filtering, and security functions.
3. **Access/Edge**: The access layer connects end-user devices, such as computers and IP phones, to the network.

This architecture provides scalability, fault tolerance, and logical segmentation of network services.

### Software-Defined Networking

Software-Defined Networking (SDN) is an architectural approach that separates the control plane, responsible for network decision-making, from the data plane, responsible for data forwarding. SDN consists of the following layers:

1. **Application Layer**: This layer includes network applications and services that interact with the SDN controller.
2. **Control Layer**: The control layer consists of the SDN controller, which manages network policies and configuration.
3. **Infrastructure Layer**: The infrastructure layer comprises network switches and routers that forward data packets according to the instructions from the SDN controller.
4. **Management Plane**: The management plane handles network management tasks, such as monitoring, provisioning, and security.

SDN offers flexibility, centralized management, and programmability, enabling organizations to adapt their network infrastructure to changing requirements.

### Spine and Leaf Architecture

The spine and leaf architecture is a scalable and high-bandwidth solution for datacenter networks. It consists of the following components:

- **Software-defined control**: A spine-and-leaf network may use a controller for centralized policy. The topology itself only describes how the switches connect.
- **Top-of-Rack Switching**: Each rack in the datacenter is connected to a top-of-rack switch, which provides connectivity to servers and other devices.
- **Backbone**: The spine layer consists of high-speed switches that interconnect all the leaf switches.
- **Traffic Flows**: In the spine and leaf architecture, traffic flows occur both north-south (between the datacenter and external networks) and east-west (between servers within the datacenter).

This architecture offers improved performance, scalability, and fault tolerance for datacenter environments.

## Cloud Concepts and Connectivity Options

Cloud computing has revolutionized the way organizations store, process, and access data and applications. Understanding cloud concepts and connectivity options is crucial for leveraging the benefits of cloud services.

### Branch Office vs. On-Premises Datacenter vs. Colocation

{{< youtube id="-V2NJCS6qSE" >}}

When considering cloud connectivity, organizations must choose between various deployment options, such as:

- **Branch Office**: Branches may use a carrier service or a VPN over an available connection. Choose transport and encryption separately.
- **On-Premises Datacenter**: A direct cloud interconnect provides a private path. Verify encryption explicitly. AWS Direct Connect, for example, does not encrypt traffic in transit by default. [AWS Direct Connect encryption](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
- **Colocation**: Organizations colocating their infrastructure in third-party datacenters can leverage the datacenter's connectivity options, such as direct cross-connects to cloud providers.

Each deployment option has unique considerations regarding network design, security, and performance.

### Storage Area Networks

{{< youtube id="prkPpAPm4lA" >}}

Storage Area Networks (SANs) provide high-performance storage connectivity over dedicated networks. SANs support various connection types, including:

- **Fibre Channel over Ethernet (FCoE)**: FCoE enables the transport of Fibre Channel storage traffic over Ethernet networks, reducing the need for separate storage-specific networks.
- **Fibre Channel**: Fibre Channel is a high-speed storage protocol that facilitates fast and reliable data transfers between servers and storage devices.
- **Internet Small Computer Systems Interface (iSCSI)**: iSCSI allows block-level storage access over IP networks, making it an affordable and flexible alternative to Fibre Channel.

SANs are critical for applications requiring high-speed and low-latency access to storage resources.

## Conclusion

Network services, connectivity options, and architectural frameworks form the foundation of modern communication and data exchange. DHCP simplifies network configuration, DNS translates domain names into IP addresses, and NTP ensures accurate time synchronization. Understanding corporate and datacenter network architecture, such as the three-tiered architecture and spine and leaf architecture, helps design scalable and efficient networks. Additionally, familiarity with cloud concepts and connectivity options enables organizations to make informed decisions about leveraging cloud services. By grasping these fundamental concepts, network administrators can build robust and reliable network infrastructures that meet the evolving needs of businesses.

## References

- DHCP: [https://www.ietf.org/rfc/rfc2131.txt](https://www.ietf.org/rfc/rfc2131.txt)
- DNS: [https://www.ietf.org/rfc/rfc1035.txt](https://www.ietf.org/rfc/rfc1035.txt)
- NTPv4: [RFC 5905](https://www.rfc-editor.org/rfc/rfc5905)
- Network Time Security: [RFC 8915](https://www.rfc-editor.org/rfc/rfc8915)
- Cloud Concepts: [https://aws.amazon.com/what-is-cloud-computing/](https://aws.amazon.com/what-is-cloud-computing/)
- [N10-009 objective 3.4, network service configuration (version 6.0 PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)


## Exam objective expansion: IPv6 services and management paths

IPv6 hosts use Stateless Address Autoconfiguration (SLAAC) to form addresses from router advertisements. A DHCPv6 service also provides configuration, depending on the network design. DNSSEC validates DNS data origin and integrity. DNS over HTTPS and DNS over TLS encrypt the client-to-resolver transport, but do not by themselves prove that returned data is correct. NTP synchronizes clocks. Precision Time Protocol provides tighter synchronization on supported networks, while Network Time Security adds authentication to NTP exchanges. Select a time source and protection method that match the accuracy and trust requirements.

Remote access uses a site-to-site VPN to connect networks or a client-to-site VPN for a remote user. A clientless portal uses a browser-mediated access model. Split tunneling sends selected destinations through the VPN and others through the local connection. Full tunneling sends the client's routed traffic through the VPN gateway. State which routes, DNS service, and controls apply in each design.

Management access uses SSH, a GUI, an API, or a console connection. A jump host creates a controlled administrative entry point. In-band management uses the production network. Out-of-band management uses a separate path, which helps during production network failures but needs its own access controls and monitoring. Record authorized users and the logging path for access events.

## Separate local name overrides from DNS answers (objective 3.4)

A workstation opens an old copy of a site while a second workstation reaches the new server. Both receive the expected answer when they query the same DNS resolver directly. **Compare the address each application uses with the resolver's answer.**

A local hosts file maps names to addresses on one machine. Depending on the operating system and application, a local mapping might take precedence over DNS. Check the hosts file, resolver order and application cache on the affected workstation. A direct DNS query bypasses some of those steps.

For a paper exercise, give PC-A a stale hosts entry for `app.lab.example` and give SRV1 the current DNS record. Explain why changing the shared record would disrupt other clients. After an approved correction to the local entry, verify both the resolved address and the site content.

### Resolve a stale DNS answer (objective 3.4)

Use this paper exercise after a planned server move. The **primary** holds the updated zone. A **secondary** obtains a copy through zone transfer. Both answer authoritatively for their zone. A **recursive resolver** follows referrals or uses a cached answer on behalf of a client.

| Query source | Zone serial | Answer for the service |
|---|---|---|
| Primary | 42 | New address |
| Secondary | 41 | Old address |
| Recursive resolver, non-authoritative answer | Not shown | Old address, 90 seconds of TTL left |

**First check.** Investigate replication to the secondary. A client cache refresh alone leaves an authoritative server returning old data. After the serials agree, check both authoritative answers and repeat the resolver query after the old TTL expires. Verify the forward zone’s A or AAAA record and the reverse zone’s PTR separately. Updating one zone does not automatically update the other.

### Diagnose a cached DNS miss {#diagnose-cached-negative-dns-answer}

**Compare the authoritative answer with the recursive cache.** At 10:00:00, the recursive resolver cached `NXDOMAIN` for `app.lab.example` for 120 seconds. At 10:00:40, both authoritative servers had the new `A` record. At 10:01:00, the recursive resolver still returned `NXDOMAIN`, with 60 seconds left on the negative answer.

**Keep the new record.** Record the resolver, response code, and remaining TTL. At 10:02:05, repeat the `A` query through that resolver and verify the service address. A separate `AAAA` query that returns `NOERROR`, an empty answer, and a zone `SOA` indicates that the name exists and has no record of the requested type.

[How recursive resolvers cache negative answers](https://www.rfc-editor.org/rfc/rfc2308.html#section-5)

### Check the IPv6 default route (objective 3.4)

A client has an IPv6 address from DHCPv6 and resolves a server’s AAAA record. Local transfers work, but the client has no route beyond the subnet. Check the router advertisement and its **router lifetime**. A zero lifetime tells hosts to exclude the sender as a default router. DHCPv6 address assignment alone supplies no default gateway. With SLAAC, also verify the advertised prefix allows autonomous address configuration.

### Choose an access path during an outage (objective 3.5)

A production routing failure cuts off the usual jump host. Changing from the graphical interface to SSH over the same failed route leaves the problem in place. Choose an independently reachable, authorized **out-of-band console**. Verify identity controls and session logging before maintenance. Once routing recovers, test the normal in-band management path from the jump host and confirm automated API checks resume.

### Choose a management interface (objective 3.5)

Use **SSH** for an encrypted command-line session, a **graphical user interface (GUI)** for an interactive status view, or an **application programming interface (API)** for repeatable inventory queries. A local **console** gives direct access when ordinary network paths fail. A remotely accessible console server still needs a working route to the administrator. Check its management network before relying on remote recovery.

### Distinguish reservations from exclusions (objective 3.4)

A printer needs a predictable address but still uses DHCP. A **reservation** associates an address with the printer’s client identity. A manually configured router uses no lease. Keep its address outside the dynamic pool or use an **exclusion**. Check the printer’s lease and compare the offered gateway and resolver with the approved scope options. If the printer changes network adapters, verify the client identifier before changing the scope.

### Protect a zone transfer and verify split DNS (objective 3.4)

An internal resolver should return the private app address for the lab domain. The public resolver should return the public service address. Query each resolver from its intended network and record the answer and TTL. Different answers are expected for split DNS. Check the client’s resolver and the configured view before changing either zone.

An authorized secondary needs to receive the new internal zone serial. Transaction Signature (TSIG) authenticates DNS messages using a shared secret and protects integrity. To protect transfer contents in transit, use zone transfer over TLS with peer authentication and authorization where supported. Verify the primary and secondary agree on the new serial and that only approved secondaries perform transfers. The public answer stays independent. [TSIG specification](https://www.rfc-editor.org/rfc/rfc8945) · [Requirements for zone transfer over TLS](https://www.rfc-editor.org/rfc/rfc9103#section-7.5)

### Check encrypted transport and DNSSEC validation (objective 3.4) {#check-dnssec-over-encrypted-dns}

The lab requires an authenticated DNS over HTTPS (DoH) connection and DNSSEC validation. Both resolvers pass the DoH connection check. Resolver A returns the expected answer for a valid signed record. It rejects the supplied invalid signed record and logs a DNSSEC validation failure. Resolver B returns both answers.

Approve A for this policy. Log the DoH connection result and both DNSSEC test results for the same resolver. A working encrypted connection proves transport protection for this check. The two signed records test whether the resolver enforces validation.

[DNSSEC validation requirements](https://www.rfc-editor.org/rfc/rfc4035#section-5)

## Next Steps

Continue with [Cloud Computing and Infrastructure Concepts](/network-plus/cloud-computing-infrastructure-concepts/) and return to the [Network+ course](/network-plus-start/).

## Progressive Lab Checkpoint 05: Network Services

This checkpoint extends the [shared course topology](/network-plus-start/#progressive-n10-009-lab). Work inside an isolated simulator copy. Save `05-before` before changing state.

**Build and verify:** Create one topic-specific diagram, configuration, capture, log, ticket, or test record covering DHCP DORA and relay, DNS recursion, secured transfers, split DNS, DNSSEC, DoH, DoT, NTP, PTP, NTS, VPN management, jump hosts, and architectures. Tie every choice to R1, R2, SW1, SW2, AP1, SRV1, or an endpoint in the shared topology. Record expected and observed results.

### Fault injection and recovery

Point DHCP relay to a wrong address. Prove the missing offer, repair it, and renew the client lease.

### Locate a failed DHCP lease (objectives 3.4 and 5.3) {#locate-failed-dhcp-lease}

PC-A still reaches SRV1 on an unexpired DHCP lease. PC-B starts without a lease. Both ports belong to VLAN 10. Use these supplied records to locate the first failure.

| Observation | Interpretation |
|---|---|
| PC-B’s `DHCPDISCOVER` reaches R1 on VLAN 10. | The client broadcast reaches the relay. |
| R1 forwards the request to the wrong server address. | The relay’s destination differs from SRV1 in the baseline. |
| SRV1 records no request from PC-B. The `USERS` pool has seven free addresses. | The failure occurs before SRV1 allocates an address. |

Restore the helper destination to SRV1 in the lab. Start a fresh exchange on PC-B. Record Discover, Offer, Request, and Acknowledgment (DORA), then compare the assigned address, prefix, gateway, and DNS server with the lab plan. PC-A’s working connection shows only that PC-A still has service.

[DHCP address allocation, RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-3.1)

### Deliverable and pass gate

Submit **`05-network-services-connectivity-options-architecture.md`** with purpose, affected nodes, risk, rollback, before evidence, fault evidence, recovery evidence, and cleanup statement.

**Pass:** The artifact covers each named topic, supports the diagnosis with evidence, restores required service, and proves cleanup.

[Previous checkpoint](/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) | [Next checkpoint](/network-plus/routing-technologies-concepts/)

### Reproducible route and filled sample

On SRV1, enable DHCP and create pool `USERS` with gateway `10.10.10.1`, DNS `10.10.30.10`, start `10.10.10.100`, mask `255.255.255.0`. On R1 G0/1.10 add `ip helper-address 10.10.30.10`. Set the pool capacity to 25 addresses and set PC-A to DHCP. Expect an available address between `10.10.10.100` and `10.10.10.124` with prefix length /24. In Simulation Mode, record discover, offer, request and acknowledgment (DORA). Supplied time rows are `NTPv4 source 10.10.30.10, stratum 3, offset 4 ms`, `NTS cookie accepted, authenticated NTP exchange`, and `PTP grandmaster GM1, offset 180 ns`. Use design rows for DoH, DoT, secured zone transfer, and jump-host work. Packet Tracer does not provide complete implementations.

### Primary reference

- [CompTIA Network+ N10-009 exam objectives](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [current N10-009 objectives, version 6.0 PDF](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
